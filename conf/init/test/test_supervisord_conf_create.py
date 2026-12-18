import os
import re
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager

import jinja2
import pytest
from six import iteritems
from supervisor.options import ServerOptions

from ..supervisord_conf_create import (
    MAX_GUNICORN_TIMEOUT,
    QUAY_OVERRIDE_SERVICES,
    QUAY_SERVICES,
    enable_config_gated_services,
    limit_services,
    override_services,
    registry_services,
)


@contextmanager
def environ(**kwargs):
    original_env = {key: os.getenv(key) for key in kwargs}
    os.environ.update(**kwargs)
    try:
        yield
    finally:
        for key, value in iteritems(original_env):
            if value is None:
                del os.environ[key]
            else:
                os.environ[key] = value


def render_supervisord_conf(config, **extra_vars):
    with open(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../supervisord.conf.jnj")
    ) as f:
        template = jinja2.Template(f.read())
    return template.render(config=config, **extra_vars)


def test_supervisord_conf_create_registry():
    config = registry_services()
    limit_services(config, [])
    rendered_config_file = render_supervisord_conf(config)

    with environ(
        QUAYPATH=".", QUAYDIR="/", QUAYCONF="/conf", DB_CONNECTION_POOLING_REGISTRY="true"
    ):
        opts = ServerOptions()

        with tempfile.NamedTemporaryFile(mode="w") as f:
            f.write(rendered_config_file)
            f.flush()

            opts.searchpaths = [f.name]
            assert opts.default_configfile() == f.name


class TestGunicornTimeouts:
    def test_registry_timeout_default(self):
        config = registry_services()
        rendered = render_supervisord_conf(config)
        match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_registry\.py", rendered)
        assert match is not None, "gunicorn-registry should have --timeout flag"
        assert match.group(1) == "30"

    def test_registry_timeout_custom(self):
        config = registry_services()
        rendered = render_supervisord_conf(config, gunicorn_registry_timeout=300)
        match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_registry\.py", rendered)
        assert match is not None
        assert match.group(1) == "300"

    def test_web_timeout_default(self):
        config = registry_services()
        rendered = render_supervisord_conf(config)
        match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_web\.py", rendered)
        assert match is not None, "gunicorn-web should have --timeout flag"
        assert match.group(1) == "30"

    def test_web_timeout_custom(self):
        config = registry_services()
        rendered = render_supervisord_conf(config, gunicorn_web_timeout=120)
        match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_web\.py", rendered)
        assert match is not None
        assert match.group(1) == "120"

    def test_web_timeout_hotreload_uses_600(self):
        config = registry_services()
        rendered = render_supervisord_conf(config, hotreload=True, gunicorn_web_timeout=120)
        match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_web\.py", rendered)
        assert match is not None
        assert match.group(1) == "600", "hotreload mode should use 600s timeout regardless"

    def test_registry_timeout_clamped_to_max(self):
        config = registry_services()
        rendered = render_supervisord_conf(
            config, gunicorn_registry_timeout=min(7200, MAX_GUNICORN_TIMEOUT)
        )
        match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_registry\.py", rendered)
        assert match is not None
        assert match.group(1) == str(MAX_GUNICORN_TIMEOUT)

    def test_web_timeout_clamped_to_max(self):
        config = registry_services()
        rendered = render_supervisord_conf(
            config, gunicorn_web_timeout=min(7200, MAX_GUNICORN_TIMEOUT)
        )
        match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_web\.py", rendered)
        assert match is not None
        assert match.group(1) == str(MAX_GUNICORN_TIMEOUT)

    def test_max_gunicorn_timeout_is_300(self):
        assert MAX_GUNICORN_TIMEOUT == 300


class TestSystemMetricsCollector:
    def test_disabled_by_default(self):
        config = registry_services()
        enable_config_gated_services(config, {})
        assert config["system-metrics-collector"]["autostart"] == "false"

    def test_enabled_by_feature_flag(self):
        config = registry_services()
        enable_config_gated_services(config, {"FEATURE_SYSTEM_METRICS_COLLECTOR": True})
        assert config["system-metrics-collector"]["autostart"] == "true"

    def test_quay_services_still_restricts(self):
        config = registry_services()
        enable_config_gated_services(config, {"FEATURE_SYSTEM_METRICS_COLLECTOR": True})
        limit_services(config, ["gunicorn-registry"])
        assert config["system-metrics-collector"]["autostart"] == "false"

    def test_override_services_takes_precedence(self):
        config = registry_services()
        enable_config_gated_services(config, {"FEATURE_SYSTEM_METRICS_COLLECTOR": True})
        override_services(config, ["system-metrics-collector=false"])
        assert config["system-metrics-collector"]["autostart"] == "false"

    def test_renders_pushgateway_url(self):
        config = registry_services()
        rendered = render_supervisord_conf(
            config, system_metrics_pushgateway_url="http://pushgw.example.com:9091"
        )
        assert 'SYSTEM_METRICS_PUSHGATEWAY_URL="http://pushgw.example.com:9091"' in rendered

    def test_renders_default_pushgateway_url_without_extra_var(self):
        # extra_vars omitted: jinja renders an empty string, and the worker
        # itself falls back to http://localhost:9091.
        config = registry_services()
        rendered = render_supervisord_conf(config)
        assert 'SYSTEM_METRICS_PUSHGATEWAY_URL=""' in rendered

    def test_config_yaml_reaches_gunicorn_commands(self, tmp_path):
        """Exercise load_app_config() and the __main__ wiring end-to-end via a real config.yaml."""
        quay_conf_dir = tmp_path / "conf"
        (quay_conf_dir / "stack").mkdir(parents=True)
        (quay_conf_dir / "stack" / "config.yaml").write_text(
            "GUNICORN_REGISTRY_TIMEOUT: 111\nGUNICORN_WEB_TIMEOUT: 45\n"
        )

        repo_conf_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")
        shutil.copy(
            os.path.join(repo_conf_dir, "supervisord.conf.jnj"),
            quay_conf_dir / "supervisord.conf.jnj",
        )

        script_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "../supervisord_conf_create.py"
        )

        env = os.environ.copy()
        env.update(
            QUAYDIR=str(tmp_path),
            QUAYPATH=".",
            QUAYCONF=str(quay_conf_dir),
            QUAY_SERVICES="",
            QUAY_OVERRIDE_SERVICES="",
            QUAY_LOGGING="stdout",
            QUAY_HOTRELOAD="false",
        )

        subprocess.run([sys.executable, script_path], env=env, check=True)

        rendered = (quay_conf_dir / "supervisord.conf").read_text()

        registry_match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_registry\.py", rendered)
        assert registry_match is not None
        assert registry_match.group(1) == "111"

        web_match = re.search(r"gunicorn --timeout=(\d+) -c .+gunicorn_web\.py", rendered)
        assert web_match is not None
        assert web_match.group(1) == "45"
