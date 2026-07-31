"""Tests for the cart module.

Three of these pass and one fails, which is deliberate: a run where *everything*
fails is easy to triage. A run with one failure among several passes is the
realistic case PipelineMedic has to handle.
"""

from __future__ import annotations

import pytest

from app.cart import Cart


def test_add_increases_subtotal() -> None:
    cart = Cart(subtotal=10.0)
    assert cart.add(5.0) == 15.0


def test_zero_discount_is_a_noop() -> None:
    cart = Cart(subtotal=100.0)
    assert cart.apply_discount(0.0) == 100.0


def test_apply_discount() -> None:
    # FAILS: apply_discount ignores `rate` and always applies 25%.
    cart = Cart(subtotal=100.0)
    assert cart.apply_discount(0.2) == 80.0


def test_invalid_rate_raises() -> None:
    cart = Cart(subtotal=100.0)
    with pytest.raises(ValueError, match="between 0 and 1"):
        cart.apply_discount(1.5)
