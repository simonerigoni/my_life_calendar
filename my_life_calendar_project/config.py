# Config
#
# python -m my_life_calendar_project.config

import os
from collections.abc import Mapping

from django.core.exceptions import ImproperlyConfigured

PROJECT_NAME = "my_life_calendar"

# Used only when DEBUG is True and DJANGO_SECRET_KEY is unset, so local
# `runserver` works with zero setup. Never used when DEBUG is False.
DEV_SECRET_KEY = "django-insecure-dev-only-not-for-production"

_TRUE_VALUES = {"1", "true", "yes", "on"}
_FALSE_VALUES = {"0", "false", "no", "off"}


def _load_local_settings():
    """
    Load the local settings
    """
    from dotenv import load_dotenv

    current_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(current_dir, "../.env")

    # A missing .env is fine: Django defaults below still work.
    if os.path.isfile(env_path):
        # Use the resolved path so this works regardless of cwd.
        # override=False: process environment wins over .env.
        load_dotenv(env_path, override=False)


def _environ(environ: Mapping[str, str] | None) -> Mapping[str, str]:
    return os.environ if environ is None else environ


def _env_bool(name: str, default: bool, environ: Mapping[str, str] | None = None) -> bool:
    """Parse a boolean environment variable."""
    raw = _environ(environ).get(name)
    if raw is None or raw.strip() == "":
        return default
    value = raw.strip().lower()
    if value in _TRUE_VALUES:
        return True
    if value in _FALSE_VALUES:
        return False
    raise ValueError(
        f"Invalid boolean for {name}: {raw!r}. Use true/false, 1/0, yes/no, or on/off."
    )


def _env_list(name: str, default: list[str], environ: Mapping[str, str] | None = None) -> list[str]:
    """Parse a comma-separated environment variable into a list of items."""
    raw = _environ(environ).get(name)
    if raw is None:
        return list(default)
    return [item for item in (part.strip() for part in raw.split(",")) if item]


def _secret_key(debug: bool, environ: Mapping[str, str] | None = None) -> str:
    """Return DJANGO_SECRET_KEY, or a dev-only fallback when DEBUG is on."""
    raw = _environ(environ).get("DJANGO_SECRET_KEY")
    if raw is not None and raw.strip():
        return raw
    if debug:
        return DEV_SECRET_KEY
    raise ImproperlyConfigured("DJANGO_SECRET_KEY is required when DEBUG is False")


if not os.getenv("ENV"):
    _load_local_settings()

ENV = os.getenv("ENV", "local")
DEBUG = _env_bool("DJANGO_DEBUG", default=True)
SECRET_KEY = _secret_key(DEBUG)
ALLOWED_HOSTS = _env_list("DJANGO_ALLOWED_HOSTS", default=[])

if __name__ == "__main__":
    print("Config")
    print(f"{PROJECT_NAME = }")
    print(f"{ENV = }")
    print(f"{DEBUG = }")
    print(f"{ALLOWED_HOSTS = }")
