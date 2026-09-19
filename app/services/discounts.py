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
    """Apply a single discount code to an order's total.

    Supports both percentage-off and flat amount-off codes.
    """
    discount = db.get_discount_code(code)
    if discount is None:
        raise DiscountError("Unknown discount code")

    if discount.amount_off is not None:
        order.total = max(0.0, round(order.total - discount.amount_off, 2))
    else:
        percent = validate_discount_percent(discount.percent_off)
        order.total = round(order.total * (1 - percent / 100), 2)
    return order


def combine_discounts(order, codes):
    """Apply several discount codes at once, e.g. a coupon plus a loyalty
    code. Percentage codes are summed (capped at the policy maximum) and
    applied first; flat amount-off codes are then subtracted on top.
    """
    total_percent = 0
    total_amount_off = 0.0
    for code in codes:
        discount = db.get_discount_code(code)
        if discount is None:
            raise DiscountError(f"Unknown discount code: {code}")
        if discount.amount_off is not None:
            total_amount_off += discount.amount_off
        else:
            total_percent += discount.percent_off

    total_percent = validate_discount_percent(total_percent)
    order.total = round(order.total * (1 - total_percent / 100), 2)
    order.total = round(order.total - total_amount_off, 2)
    return order
