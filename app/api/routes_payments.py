"""
Payment-related API endpoints.
"""

from app import db
from app.auth import login_required, require_order_owner
from app.services import payments as payments_service


@login_required
@require_order_owner(lambda order_id: db.get_order(order_id))
def charge_order(ctx, order_id):
    """POST /orders/<order_id>/pay

    Charges the customer for an order.
    """
    order = db.get_order(order_id)
    return payments_service.process_payment(order)
