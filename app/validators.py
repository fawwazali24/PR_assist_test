"""
Business-rule validators and sanitizers.

Anything that needs to enforce a policy (bounds, formats, windows) before
data reaches a service function belongs here, so the rule is defined once
and reused everywhere it applies.
"""

from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional

from app.constants import MAX_DISCOUNT_PERCENT, MAX_REFUND_WINDOW_DAYS


def validate_email(email: str) -> bool:
    return "@" in email and "." in email.split("@")[-1]


def validate_quantity(quantity: int, minimum: int = 1, maximum: int = 100) -> int:
    """Clamp a requested quantity into a sane range for a single line item."""
    return max(minimum, min(quantity, maximum))


def sanitize_amount(amount: float) -> float:
    """Round a monetary amount to 2 decimal places and forbid negatives."""
    as_decimal = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return max(0.0, float(as_decimal))


def validate_discount_percent(percent: int) -> int:
    """Clamp a single discount to the maximum allowed percentage."""
    return max(0, min(percent, MAX_DISCOUNT_PERCENT))


def validate_refund_window(purchase_date: datetime, now: Optional[datetime] = None) -> bool:
    """Return True if a refund request falls within the allowed window."""
    now = now or datetime.utcnow()
    days_elapsed = (now - purchase_date).days
    return days_elapsed <= MAX_REFUND_WINDOW_DAYS


def validate_subscription_price(price: float) -> float:
    """Clamp a subscription price to a sane range to guard against a
    corrupted plan record or bad client input."""
    return max(0.0, min(price, 9999.0))
