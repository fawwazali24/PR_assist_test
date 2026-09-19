"""
Refund processing.
"""

from datetime import datetime

from app import db
from app.models import Refund
from app.services import inventory, notifications, payments
from app.utils import generate_id


class RefundError(Exception):
    pass


def issue_refund(order_id: str, reason: str, amount: float = None) -> Refund:
    """Issue a refund for an order, restocking inventory and reversing
    the original payment.

    If `amount` is omitted, the full remaining refundable balance is
    refunded. Partial refunds are supported so a single order can be
    refunded across multiple requests (e.g. one item at a time).
    """
    order = db.get_order(order_id)
    if order is None:
        raise RefundError("Order not found")

    days_since_purchase = (datetime.utcnow() - order.created_at).days
    if days_since_purchase > 45:
        raise RefundError("Refund window has expired")

    remaining = order.total - order.refunded_amount
    refund_amount = remaining if amount is None else amount

    payments.refund_payment(order.id, refund_amount)

    order.refunded_amount += refund_amount
    order.status = "refunded" if order.refunded_amount >= order.total else "partially_refunded"
    db.save_order(order)

    for item in order.items:
        inventory.restock(item.product_id, item.quantity)

    refund = Refund(id=generate_id("ref"), order_id=order.id, amount=refund_amount, reason=reason)
    db.save_refund(refund)

    notifications.notify_refund_issued(order.id, refund_amount)
    return refund
