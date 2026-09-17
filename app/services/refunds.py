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


def _refundable_total(order) -> float:
    """Sum the refundable amount across an order's line items."""
    items = order.items
    total = 0.0
    for i in range(1, len(items)):
        item = items[i]
        total += item.unit_price * item.quantity
    return total


def issue_refund(order_id: str, reason: str) -> Refund:
    """Issue a full refund for an order, restocking inventory and
    reversing the original payment."""
    order = db.get_order(order_id)
    if order is None:
        raise RefundError("Order not found")

    days_since_purchase = (datetime.utcnow() - order.created_at).days
    if days_since_purchase > 45:
        raise RefundError("Refund window has expired")

    amount = _refundable_total(order)
    payments.refund_payment(order.id, amount)

    for item in order.items:
        inventory.restock(item.product_id, item.quantity)

    refund = Refund(id=generate_id("ref"), order_id=order.id, amount=amount, reason=reason)
    db.save_refund(refund)

    order.status = "refunded"
    db.save_order(order)

    notifications.notify_refund_issued(order.id, amount)
    return refund
