"""A tiny shopping-cart module.

Deliberately contains one arithmetic bug so that the test suite fails in a
realistic way (an assertion mismatch with a diff), rather than by an obviously
artificial `assert False`.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Cart:
    """A shopping cart with a subtotal in currency units."""

    subtotal: float

    def apply_discount(self, rate: float) -> float:
        """Return the subtotal after applying a fractional discount.

        Args:
            rate: Discount as a fraction between 0 and 1, e.g. 0.2 for 20%.

        Returns:
            The discounted total.

        Raises:
            ValueError: If ``rate`` is outside the range [0, 1].
        """
        if not 0 <= rate <= 1:
            raise ValueError(f"rate must be between 0 and 1, got {rate}")
        # BUG (intentional): the rate is scaled by 1.25 before being applied, so
        # a 20% discount takes off 25%. Chosen over a flat `* 0.75` so that the
        # zero-discount case still passes — one failure among several passes is
        # the realistic triage scenario, and it keeps each run's failure count
        # unambiguous for accuracy measurement.
        return self.subtotal * (1 - rate * 1.25)

    def add(self, amount: float) -> float:
        """Add an amount to the subtotal and return the new value."""
        self.subtotal += amount
        return self.subtotal
