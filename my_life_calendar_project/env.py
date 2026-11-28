"""Read Django settings from the process environment.

A project-root `.env` may be loaded first (see `load_env_file`); values
already set in the process environment take precedence.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

# Used only when DEBUG is True and DJANGO_SECRET_KEY is unset, so local
# `runserver` works with zero setup. Never used when DEBUG is False.
DEV_SECRET_KEY = "django-insecure-dev-only-not-for-production"

_TRUE_VALUES = {"1", "true", "yes", "on"}
_FALSE_VALUES = {"0", "false", "no", "off"}


def _environ(environ: Mapping[str, str] | None) -> Mapping[str, str]:
    return os.environ if environ is None else environ


def load_env_file(path: Path) -> None:
    """Load a `.env` file if it exists.

    Existing process environment variables are left unchanged
    (`override=False`), so CI and production can still inject secrets.
    A missing file is ignored.
    """
    load_dotenv(path, override=False)


def env_bool(name: str, default: bool, environ: Mapping[str, str] | None = None) -> bool:
    """Parse a boolean environment variable.

    Accepts 1/true/yes/on and 0/false/no/off (case-insensitive). Unset or
    blank values use *default*; anything else raises ValueError.
    """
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


def env_list(name: str, default: list[str], environ: Mapping[str, str] | None = None) -> list[str]:
    """Parse a comma-separated environment variable into a list of items.

    Unset uses *default*. A blank or whitespace-only value is an empty list.
    Empty items after splitting are dropped.
    """
    raw = _environ(environ).get(name)
    if raw is None:
        return list(default)
    return [item for item in (part.strip() for part in raw.split(",")) if item]


def env_secret_key(debug: bool, environ: Mapping[str, str] | None = None) -> str:
    """Return DJANGO_SECRET_KEY, or a dev-only fallback when DEBUG is on.

    Production (DEBUG=False) must set DJANGO_SECRET_KEY; there is no fallback.
    """
    raw = _environ(environ).get("DJANGO_SECRET_KEY")
    if raw is not None and raw.strip():
        return raw
    if debug:
        return DEV_SECRET_KEY
    raise ImproperlyConfigured("DJANGO_SECRET_KEY is required when DEBUG is False")
