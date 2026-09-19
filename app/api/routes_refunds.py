"""
Refund-related API endpoints.
"""

from app.auth import login_required
from app.services import refunds as refunds_service


@login_required
def issue_refund(ctx, order_id, reason, amount=None):
    """POST /orders/<order_id>/refund

    Issues a refund for the given order. Pass `amount` to refund less
    than the full remaining balance.
    """
    return refunds_service.issue_refund(order_id, reason, amount=amount)
