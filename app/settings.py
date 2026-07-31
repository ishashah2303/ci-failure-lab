"""Configuration loading that requires an environment variable.

Used by the missing-env-var workflow: the code raises a ``KeyError``-flavoured
error at import/startup time, which is the shape of a very common real CI
failure ("works locally, fails in CI because the secret was never added").
"""

from __future__ import annotations

import os


class MissingConfigError(RuntimeError):
    """Raised when a required environment variable is absent."""


def get_database_url() -> str:
    """Return the configured database URL.

    Returns:
        The value of ``DATABASE_URL``.

    Raises:
        MissingConfigError: If ``DATABASE_URL`` is not set.
    """
    try:
        return os.environ["DATABASE_URL"]
    except KeyError as exc:
        raise MissingConfigError(
            "DATABASE_URL is not set. Add it to the workflow's env block or to "
            "the repository secrets."
        ) from exc


def get_api_token() -> str:
    """Return the configured API token.

    Returns:
        The value of ``API_TOKEN``.

    Raises:
        MissingConfigError: If ``API_TOKEN`` is not set.
    """
    value = os.environ.get("API_TOKEN")
    if not value:
        raise MissingConfigError("API_TOKEN is not set.")
    return value
