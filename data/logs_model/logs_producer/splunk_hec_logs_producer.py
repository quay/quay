import json
import logging
import time
from calendar import timegm
from datetime import datetime

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from data.logs_model.logs_producer import LogSendException
from data.logs_model.logs_producer.interface import LogProducerInterface
from data.model import config

logger = logging.getLogger(__name__)


def _splunk_json_serialize(obj):
    """
    Custom JSON serializer for Splunk log entries.
    Converts datetime objects to Unix epoch timestamps instead of
    using str() which produces ambiguous ISO strings without timezone info.
    """
    if isinstance(obj, datetime):
        return timegm(obj.utctimetuple())
    return str(obj)


class SplunkHECLogsProducer(LogProducerInterface):
    """
    Log producer for writing log entries to Splunk via HTTP Event Collector (HEC).
    """

    def __init__(
        self,
        host,
        port,
        hec_token,
        url_scheme="https",
        verify_ssl=True,
        ssl_ca_path=None,
        index=None,
        splunk_host=None,
        splunk_sourcetype=None,
        timeout=5,
        max_retries=1,
        pool_maxsize=10,
        session_max_age=300,
        **kwargs,  # Ignore extra config params (search_host, search_timeout, etc.)
    ):
        splunk_port = port if port else (443 if verify_ssl else 80)
        self.hec_url = f"{url_scheme}://{host}:{splunk_port}/services/collector/event"
        self.headers = {
            "Authorization": f"Splunk {hec_token}",
            "Content-Type": "application/json",
        }
        self.verify_ssl = verify_ssl
        if not verify_ssl:
            self.ssl_verify_context = False
        else:
            self.ssl_verify_context = ssl_ca_path if ssl_ca_path else True

        self.index = index
        self.splunk_host = splunk_host
        self.splunk_sourcetype = splunk_sourcetype
        self.timeout = timeout
        self.pool_maxsize = pool_maxsize

        self.retry = Retry(
            total=max_retries,
            # do not retry on read errors as Splunk might have already
            # accepted the event
            read=0,
            # guard against SSLError popping up when the event has already been
            # sent (edge case)
            other=0,
            backoff_factor=0.2,
            status_forcelist=(429, 503),
            allowed_methods=frozenset(["POST"]),
            # don't let the server stall a request thread
            respect_retry_after_header=False,
            raise_on_status=False,
        )

        # recycle complete session every 5 minutes so
        # connections get refreshed
        self.session_max_age = session_max_age
        self._new_session()

    def _new_session(self):
        session = requests.Session()
        adapter = HTTPAdapter(
            pool_connections=1,
            pool_maxsize=self.pool_maxsize,
            max_retries=self.retry,
        )
        session.mount("https://", adapter)
        session.mount("http://", adapter)

        self.session = session
        self._session_created_at = time.monotonic()

    def _get_session(self):
        if time.monotonic() - self._session_created_at >= self.session_max_age:
            old_session = self.session
            self._new_session()
            # operations already in flight complete before session closes
            old_session.close()
        return self.session

    def send(self, log):
        try:
            host = self.splunk_host if self.splunk_host else config.app_config["SERVER_HOSTNAME"]
            sourcetype = self.splunk_sourcetype if self.splunk_sourcetype else "access_combined"

            log_event = {
                "event": log,
                "sourcetype": sourcetype,
                "host": host,
            }

            if self.index:
                log_event["index"] = self.index

            log_data = json.dumps(
                log_event, sort_keys=True, default=_splunk_json_serialize, ensure_ascii=False
            ).encode("utf-8")

            response = self._get_session().post(
                self.hec_url,
                headers=self.headers,
                data=log_data,
                verify=self.ssl_verify_context,
                timeout=self.timeout,
            )
            response.raise_for_status()
        except Exception as e:
            logger.exception("Failed to send log to Splunk via HEC: %s", e)
            raise LogSendException(f"Failed to send log to Splunk via HEC: {e}")
