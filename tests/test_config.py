import os

import pytest
from django.core.exceptions import ImproperlyConfigured

from my_life_calendar_project.config import env_bool, env_list, env_secret_key, load_env_file


def test_env_bool_uses_default_when_unset():
    assert env_bool("DJANGO_DEBUG", default=True, environ={}) is True
    assert env_bool("DJANGO_DEBUG", default=False, environ={}) is False


def test_env_bool_parses_true_and_false_values():
    for raw in ("1", "true", "TRUE", "Yes", "on"):
        assert env_bool("DJANGO_DEBUG", default=False, environ={"DJANGO_DEBUG": raw}) is True
    for raw in ("0", "false", "FALSE", "No", "off"):
        assert env_bool("DJANGO_DEBUG", default=True, environ={"DJANGO_DEBUG": raw}) is False


def test_env_bool_rejects_invalid_value():
    with pytest.raises(ValueError, match="DJANGO_DEBUG"):
        env_bool("DJANGO_DEBUG", default=True, environ={"DJANGO_DEBUG": "maybe"})


def test_env_list_splits_and_strips():
    assert env_list(
        "DJANGO_ALLOWED_HOSTS",
        default=[],
        environ={"DJANGO_ALLOWED_HOSTS": "example.com, www.example.com ,"},
    ) == ["example.com", "www.example.com"]


def test_env_list_uses_default_when_unset():
    assert env_list("DJANGO_ALLOWED_HOSTS", default=["localhost"], environ={}) == ["localhost"]


def test_env_list_blank_value_is_empty():
    assert (
        env_list(
            "DJANGO_ALLOWED_HOSTS",
            default=["localhost"],
            environ={"DJANGO_ALLOWED_HOSTS": "  "},
        )
        == []
    )


def test_env_secret_key_uses_environment_value():
    assert (
        env_secret_key(debug=False, environ={"DJANGO_SECRET_KEY": "prod-secret"}) == "prod-secret"
    )


def test_env_secret_key_falls_back_in_debug():
    key = env_secret_key(debug=True, environ={})
    assert key.startswith("django-insecure-")


def test_env_secret_key_required_when_debug_is_off():
    with pytest.raises(ImproperlyConfigured, match="DJANGO_SECRET_KEY"):
        env_secret_key(debug=False, environ={})
    with pytest.raises(ImproperlyConfigured, match="DJANGO_SECRET_KEY"):
        env_secret_key(debug=False, environ={"DJANGO_SECRET_KEY": "  "})


def test_load_env_file_fills_missing_vars(tmp_path, monkeypatch):
    monkeypatch.delenv("DJANGO_ALLOWED_HOSTS", raising=False)
    env_file = tmp_path / ".env"
    env_file.write_text("DJANGO_ALLOWED_HOSTS=from-file.example\n")
    load_env_file(env_file)
    assert os.environ["DJANGO_ALLOWED_HOSTS"] == "from-file.example"


def test_load_env_file_does_not_override_existing_vars(tmp_path, monkeypatch):
    monkeypatch.setenv("DJANGO_DEBUG", "false")
    env_file = tmp_path / ".env"
    env_file.write_text("DJANGO_DEBUG=true\n")
    load_env_file(env_file)
    assert os.environ["DJANGO_DEBUG"] == "false"


def test_load_env_file_missing_is_ok(tmp_path):
    load_env_file(tmp_path / ".env")


def test_django_env_setting_is_exposed():
    from django.conf import settings as django_settings

    expected = os.environ.get("ENV", "local")
    assert django_settings.ENV == expected
