"""
Discount-related API endpoints.
"""

from app import db
from app.auth import login_required, require_order_owner
from app.services import discounts as discounts_service


@login_required
@require_order_owner(lambda order_id, code: db.get_order(order_id))
def apply_discount(ctx, order_id, code):
    """POST /orders/<order_id>/discount"""
    order = db.get_order(order_id)
    return discounts_service.apply_discount(order, code)


@login_required
@require_order_owner(lambda order_id, codes: db.get_order(order_id))
def combine_discounts(ctx, order_id, codes):
    """POST /orders/<order_id>/discounts/combine

    Accepts multiple discount codes to be stacked in a single promotion.
    """
    order = db.get_order(order_id)
    return discounts_service.combine_discounts(order, codes)
