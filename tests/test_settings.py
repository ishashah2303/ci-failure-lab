"""Tests that require environment variables to be present.

These pass locally (where a developer has a .env) and fail in the missing-env-var
workflow, reproducing the classic "works on my machine" CI failure.
"""

from __future__ import annotations

from app.settings import get_api_token, get_database_url


def test_database_url_is_configured() -> None:
    assert get_database_url().startswith("postgresql://")


def test_api_token_is_configured() -> None:
    assert len(get_api_token()) > 0
