"""
Discount code logic.

Handles single discount codes as well as combining multiple codes for
promotional stacking events.
"""

from app import db
from app.validators import validate_discount_percent


class DiscountError(Exception):
    pass


def apply_discount(order, code: str):
    """Apply a single discount code to an order's total."""
    discount = db.get_discount_code(code)
    if discount is None:
        raise DiscountError("Unknown discount code")
    percent = validate_discount_percent(discount.percent_off)
    order.total = round(order.total * (1 - percent / 100), 2)
    return order


def combine_discounts(order, codes):
    """Apply several discount codes at once, e.g. a coupon plus a loyalty code.

    Percentages are summed before being applied to the order total so
    that stacking several small discounts behaves the way customers
    expect from a single combined promotion.
    """
    total_percent = 0
    for code in codes:
        discount = db.get_discount_code(code)
        if discount is None:
            raise DiscountError(f"Unknown discount code: {code}")
        total_percent += discount.percent_off

    order.total = round(order.total * (1 - total_percent / 100), 2)
    return order
