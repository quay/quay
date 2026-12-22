import json
import logging
import os.path
import re
from html.parser import HTMLParser
from unittest import mock
from urllib.parse import urlparse

import requests
from flask_mail import Message
from requests import Request

import features
from app import OVERRIDE_CONFIG_DIRECTORY, app, mail
from data import model
from util.fips import login_fips_safe
from util.jsontemplate import JSONTemplate, JSONTemplateParseException
from util.security.ssrf import (
    get_environment_proxy_config,
    validate_external_registry_url,
)
from util.validation import validate_email
from workers.queueworker import JobException

logger = logging.getLogger(__name__)

METHOD_TIMEOUT = app.config.get("NOTIFICATION_SEND_TIMEOUT", 10)  # Seconds
MAIL_DEFAULT_SENDER = app.config.get("MAIL_DEFAULT_SENDER", "admin@example.com")
SSL_FILENAMES = ["ssl.cert", "ssl.key"]


class InvalidNotificationMethodException(Exception):
    pass


class CannotValidateNotificationMethodException(Exception):
    pass


class NotificationMethodPerformException(JobException):
    pass


def _ssl_cert():
    if app.config["PREFERRED_URL_SCHEME"] == "https":
        cert_files = tuple([OVERRIDE_CONFIG_DIRECTORY + f for f in SSL_FILENAMES])
        cert_exists = all([os.path.isfile(f) for f in cert_files])
        return cert_files if cert_exists else None

    return None


def _url_for_log(url):
    """
    Return a URL safe for logs/error messages.

    Strips userinfo and redacts path/query/fragment so webhook tokens and
    embedded credentials are not written in clear text.
    """
    if not url:
        return url
    try:
        parsed = urlparse(url)
        host = parsed.hostname or ""
        if not host:
            return "<redacted>"
        if parsed.port is not None:
            host = f"{host}:{parsed.port}"
        scheme = parsed.scheme or "https"
        return f"{scheme}://{host}/<redacted>"
    except Exception:
        return "<redacted>"


def _validate_outbound_notification_url(url):
    """
    Validate a user-supplied notification callback URL against SSRF rules.

    Uses the shared helper (DNS + private/metadata IP checks) already applied to
    mirrors, proxy cache, and export-log callbacks. Passes process proxy env so
    allowlisted hosts that only resolve via HTTP(S)_PROXY are handled the same
    way as other SSRF-validated outbound URLs. Also honors the legacy
    WEBHOOK_HOSTNAME_BLACKLIST config as an extra deny list.
    """
    validate_external_registry_url(
        url,
        resolve_dns=True,
        allowed_hosts=app.config.get("SSRF_ALLOWED_HOSTS", []),
        proxy_config=get_environment_proxy_config(),
    )

    # Match requests' authority normalization (e.g. %65vil.domain -> evil.domain)
    # so percent-encoding cannot bypass WEBHOOK_HOSTNAME_BLACKLIST.
    try:
        prepared_url = Request("GET", url).prepare().url
    except Exception:
        prepared_url = None
    hostname = (urlparse(prepared_url or url).hostname or "").lower()
    extra_blocked = {
        entry.lower() for entry in (app.config.get("WEBHOOK_HOSTNAME_BLACKLIST") or []) if entry
    }
    if hostname in extra_blocked:
        raise ValueError(f"Hostname '{hostname}' is not allowed")


class NotificationMethod(object):
    def __init__(self):
        pass

    @classmethod
    def method_name(cls):
        """
        Particular method implemented by subclasses.
        """
        raise NotImplementedError

    def validate(self, namespace_name, repo_name, config_data):
        """
        Validates that the notification can be created with the given data.

        Throws a CannotValidateNotificationMethodException on failure.
        """
        raise NotImplementedError

    def perform(self, notification_obj, event_handler, notification_data):
        """
        Performs the notification method.

        notification_obj: The notification namedtuple.
        event_handler: The NotificationEvent handler.
        notification_data: The dict of notification data placed in the queue.
        """
        raise NotImplementedError

    @classmethod
    def get_method(cls, methodname):
        for subc in cls.__subclasses__():
            if subc.method_name() == methodname:
                return subc()

        raise InvalidNotificationMethodException("Unable to find method: %s" % methodname)


class QuayNotificationMethod(NotificationMethod):
    @classmethod
    def method_name(cls):
        return "quay_notification"

    def validate(self, namespace_name, repo_name, config_data):
        _, err_message, _ = self.find_targets(namespace_name, config_data)
        if err_message:
            raise CannotValidateNotificationMethodException(err_message)

    def find_targets(self, namespace_name, config_data):
        target_info = config_data.get("target", None)
        if not target_info or not target_info.get("kind"):
            return (True, "Missing target", [])

        if target_info["kind"] == "user":
            target = model.user.get_nonrobot_user(target_info["name"])
            if not target:
                # Just to be safe.
                return (True, "Unknown user %s" % target_info["name"], [])

            return (True, None, [target])
        elif target_info["kind"] == "org":
            try:
                target = model.organization.get_organization(target_info["name"])
            except model.organization.InvalidOrganizationException:
                return (True, "Unknown organization %s" % target_info["name"], None)

            # Only repositories under the organization can cause notifications to that org.
            if target_info["name"] != namespace_name:
                return (False, "Organization name must match repository namespace")

            return (True, None, [target])
        elif target_info["kind"] == "team":
            # Lookup the team.
            org_team = None
            try:
                org_team = model.team.get_organization_team(namespace_name, target_info["name"])
            except model.InvalidTeamException:
                # Probably deleted.
                return (True, "Unknown team %s" % target_info["name"], None)

            # Lookup the team's members
            return (True, None, model.organization.get_organization_team_members(org_team.id))

    def perform(self, notification_obj, event_handler, notification_data):
        repository = notification_obj.repository
        if not repository:
            # Probably deleted.
            return

        # Lookup the target user or team to which we'll send the notification.
        config_data = notification_obj.method_config_dict
        status, err_message, target_users = self.find_targets(
            repository.namespace_name, config_data
        )
        if not status:
            raise NotificationMethodPerformException(err_message)

        # For each of the target users, create a notification.
        for target_user in set(target_users or []):
            model.notification.create_notification(
                event_handler.event_name(), target_user, metadata=notification_data["event_data"]
            )


class EmailMethod(NotificationMethod):
    @classmethod
    def method_name(cls):
        return "email"

    def validate(self, namespace_name, repo_name, config_data):
        if repo_name is None:
            return

        email = config_data.get("email", "")
        if not email:
            raise CannotValidateNotificationMethodException("Missing e-mail address")

        record = model.repository.get_email_authorized_for_repo(namespace_name, repo_name, email)
        if not record or not record.confirmed:
            raise CannotValidateNotificationMethodException(
                "The specified e-mail address "
                "is not authorized to receive "
                "notifications for this repository"
            )

    def _resolve_namespace_recipients(self, namespace_name):
        namespace_user = model.user.get_user_or_org(namespace_name)
        if not namespace_user:
            return []

        if namespace_user.organization:
            if validate_email(namespace_user.email):
                return [namespace_user.email]

            admins = model.organization.get_admin_users(namespace_user)
            return [admin.email for admin in admins if validate_email(admin.email)]

        if namespace_user.email:
            return [namespace_user.email]

        return []

    def perform(self, notification_obj, event_handler, notification_data):
        repository = notification_obj.repository

        if repository and repository.name is None:
            recipients = self._resolve_namespace_recipients(repository.namespace_name)
        else:
            config_data = notification_obj.method_config_dict
            email = config_data.get("email", "")
            recipients = [email] if email else []

        if not recipients:
            return

        with app.app_context():
            msg = Message(
                event_handler.get_summary(notification_data["event_data"], notification_data),
                recipients=recipients,
            )
            msg.html = event_handler.get_message(notification_data["event_data"], notification_data)

            try:
                if features.FIPS:
                    assert app.config[
                        "MAIL_USE_TLS"
                    ], "MAIL_USE_TLS must be enabled to use SMTP in FIPS mode."
                    with mock.patch("smtplib.SMTP.login", login_fips_safe):
                        mail.send(msg)
                else:
                    mail.send(msg)
            except Exception as ex:
                logger.exception("Email was unable to be sent")
                raise NotificationMethodPerformException(str(ex))


class WebhookMethod(NotificationMethod):
    @classmethod
    def method_name(cls):
        return "webhook"

    def validate(self, namespace_name, repo_name, config_data):
        # Validate the URL.
        url = config_data.get("url", "")
        if not url:
            raise CannotValidateNotificationMethodException("Missing webhook URL")

        try:
            _validate_outbound_notification_url(url)
        except ValueError:
            raise CannotValidateNotificationMethodException("Invalid webhook URL")

        # If a template was specified, ensure it is a valid template.
        template = config_data.get("template")
        if template:
            # Validate template.
            try:
                JSONTemplate(template)
            except JSONTemplateParseException as jtpe:
                raise CannotValidateNotificationMethodException(str(jtpe))

    def perform(self, notification_obj, event_handler, notification_data):
        config_data = notification_obj.method_config_dict
        url = config_data.get("url", "")
        if not url:
            return

        # Re-validate at delivery time for legacy configs and records changed since creation.
        try:
            _validate_outbound_notification_url(url)
        except ValueError:
            logger.error("Invalid webhook URL: %s", _url_for_log(url))
            raise NotificationMethodPerformException("Invalid webhook URL")

        payload = notification_data["event_data"]
        template = config_data.get("template")
        if template:
            try:
                jt = JSONTemplate(template)
                payload = jt.apply(payload)
            except JSONTemplateParseException as jtpe:
                logger.exception("Got exception when trying to process template `%s`", template)
                raise NotificationMethodPerformException(str(jtpe))

        headers = {"Content-type": "application/json"}

        try:
            # Do not follow redirects: a public URL can 302 to an internal address
            # after SSRF validation. Matches export-log callback behavior.
            resp = requests.post(
                url,
                data=json.dumps(payload),
                headers=headers,
                cert=_ssl_cert(),
                timeout=METHOD_TIMEOUT,
                allow_redirects=False,
            )
            if resp.status_code // 100 != 2:
                error_message = "%s response for webhook to url: %s" % (
                    resp.status_code,
                    _url_for_log(url),
                )
                logger.error(error_message)
                logger.error(resp.content)
                raise NotificationMethodPerformException(error_message)

        except requests.exceptions.RequestException as ex:
            logger.exception("Webhook was unable to be sent")
            raise NotificationMethodPerformException(str(ex))


class FlowdockMethod(NotificationMethod):
    """
    Method for sending notifications to Flowdock via the Team Inbox API:

    https://www.flowdock.com/api/team-inbox
    """

    @classmethod
    def method_name(cls):
        return "flowdock"

    def validate(self, namespace_name, repo_name, config_data):
        token = config_data.get("flow_api_token", "")
        if not token:
            raise CannotValidateNotificationMethodException("Missing Flowdock API Token")

    def perform(self, notification_obj, event_handler, notification_data):
        config_data = notification_obj.method_config_dict
        token = config_data.get("flow_api_token", "")
        if not token:
            return

        owner = model.user.get_user_or_org(notification_obj.repository.namespace_name)
        if not owner:
            # Something went wrong.
            return

        url = "https://api.flowdock.com/v1/messages/team_inbox/%s" % token
        headers = {"Content-type": "application/json"}
        payload = {
            "source": "Quay",
            "from_address": MAIL_DEFAULT_SENDER,
            "subject": event_handler.get_summary(
                notification_data["event_data"], notification_data
            ),
            "content": event_handler.get_message(
                notification_data["event_data"], notification_data
            ),
            "from_name": owner.username,
            "project": (
                notification_obj.repository.namespace_name
                + (
                    " " + notification_obj.repository.name
                    if notification_obj.repository.name
                    else ""
                )
            ),
            "tags": ["#" + event_handler.event_name()],
            "link": notification_data["event_data"]["homepage"],
        }

        try:
            resp = requests.post(
                url, data=json.dumps(payload), headers=headers, timeout=METHOD_TIMEOUT
            )
            if resp.status_code // 100 != 2:
                error_message = "%s response for flowdock to url: %s" % (resp.status_code, url)
                logger.error(error_message)
                logger.error(resp.content)
                raise NotificationMethodPerformException(error_message)

        except requests.exceptions.RequestException as ex:
            logger.exception("Flowdock method was unable to be sent")
            raise NotificationMethodPerformException(str(ex))


class HipchatMethod(NotificationMethod):
    """
    Method for sending notifications to Hipchat via the API:

    https://www.hipchat.com/docs/apiv2/method/send_room_notification
    """

    @classmethod
    def method_name(cls):
        return "hipchat"

    def validate(self, namespace_name, repo_name, config_data):
        if not config_data.get("notification_token", ""):
            raise CannotValidateNotificationMethodException(
                "Missing Hipchat Room Notification Token"
            )

        if not config_data.get("room_id", ""):
            raise CannotValidateNotificationMethodException("Missing Hipchat Room ID")

    def perform(self, notification_obj, event_handler, notification_data):
        config_data = notification_obj.method_config_dict
        token = config_data.get("notification_token", "")
        room_id = config_data.get("room_id", "")

        if not token or not room_id:
            return

        owner = model.user.get_user_or_org(notification_obj.repository.namespace_name)
        if not owner:
            # Something went wrong.
            return

        url = "https://api.hipchat.com/v2/room/%s/notification?auth_token=%s" % (room_id, token)

        level = event_handler.get_level(notification_data["event_data"], notification_data)
        color = {
            "info": "gray",
            "warning": "yellow",
            "error": "red",
            "success": "green",
            "primary": "purple",
        }.get(level, "gray")

        headers = {"Content-type": "application/json"}
        payload = {
            "color": color,
            "message": event_handler.get_message(
                notification_data["event_data"], notification_data
            ),
            "notify": level == "error",
            "message_format": "html",
        }

        try:
            resp = requests.post(
                url, data=json.dumps(payload), headers=headers, timeout=METHOD_TIMEOUT
            )
            if resp.status_code // 100 != 2:
                error_message = "%s response for hipchat to url: %s" % (resp.status_code, url)
                logger.error(error_message)
                logger.error(resp.content)
                raise NotificationMethodPerformException(error_message)

        except requests.exceptions.RequestException as ex:
            logger.exception("Hipchat method was unable to be sent")
            raise NotificationMethodPerformException(str(ex))


class SlackAdjuster(HTMLParser):
    def __init__(self):
        super().__init__()
        self.reset()
        self.result = []

    def handle_data(self, d):
        self.result.append(d)

    def get_attr(self, attrs, name):
        for attr in attrs:
            if attr[0] == name:
                return attr[1]

        return ""

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.result.append("<%s|" % (self.get_attr(attrs, "href"),))

        if tag == "i":
            self.result.append("_")

        if tag == "b" or tag == "strong":
            self.result.append("*")

        if tag == "img":
            self.result.append("")

    def handle_endtag(self, tag):
        if tag == "a":
            self.result.append(">")

        if tag == "b" or tag == "strong":
            self.result.append("*")

        if tag == "i":
            self.result.append("_")

    def get_data(self):
        return "".join(self.result)


def adjust_tags(html):
    s = SlackAdjuster()
    s.feed(html)
    return s.get_data()


class SlackMethod(NotificationMethod):
    """
    Method for sending notifications to Slack via the API:

    https://api.slack.com/docs/attachments
    """

    @classmethod
    def method_name(cls):
        return "slack"

    def validate(self, namespace_name, repo_name, config_data):
        url = config_data.get("url", "")
        if not url:
            raise CannotValidateNotificationMethodException("Missing Slack Callback URL")

        try:
            _validate_outbound_notification_url(url)
        except ValueError:
            raise CannotValidateNotificationMethodException("Invalid Slack Callback URL")

    def format_for_slack(self, message):
        message = message.replace("\n", " ")
        message = re.sub(r"\s+", " ", message)
        message = message.replace("<br>", "\n")
        return adjust_tags(message)

    def perform(self, notification_obj, event_handler, notification_data):
        config_data = notification_obj.method_config_dict
        url = config_data.get("url", "")
        if not url:
            return

        try:
            _validate_outbound_notification_url(url)
        except ValueError:
            logger.error("Invalid Slack callback URL: %s", _url_for_log(url))
            raise NotificationMethodPerformException("Invalid Slack Callback URL")

        owner = model.user.get_user_or_org(notification_obj.repository.namespace_name)
        if not owner:
            # Something went wrong.
            return

        level = event_handler.get_level(notification_data["event_data"], notification_data)
        color = {
            "info": "#ffffff",
            "warning": "warning",
            "error": "danger",
            "success": "good",
            "primary": "good",
        }.get(level, "#ffffff")

        summary = event_handler.get_summary(notification_data["event_data"], notification_data)
        message = event_handler.get_message(notification_data["event_data"], notification_data)

        headers = {"Content-type": "application/json"}
        payload = {
            "text": summary,
            "username": "quayiobot",
            "attachments": [
                {
                    "fallback": summary,
                    "text": self.format_for_slack(message),
                    "color": color,
                    "mrkdwn_in": ["text"],
                }
            ],
        }

        try:
            # Do not follow redirects: a public URL can 302 to an internal address
            # after SSRF validation. Matches export-log callback behavior.
            resp = requests.post(
                url,
                data=json.dumps(payload),
                headers=headers,
                timeout=METHOD_TIMEOUT,
                allow_redirects=False,
            )
            if resp.status_code // 100 != 2:
                error_message = "%s response for Slack to url: %s" % (
                    resp.status_code,
                    _url_for_log(url),
                )
                logger.error(error_message)
                logger.error(resp.content)
                raise NotificationMethodPerformException(error_message)

        except requests.exceptions.RequestException as ex:
            logger.exception("Slack method was unable to be sent: %s", str(ex))
            raise NotificationMethodPerformException(str(ex))
