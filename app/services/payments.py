"""
Payment processing.

Talks to a (simulated) payment gateway and records the result.
"""

from app import db
from app.models import Payment
from app.services import notifications
from app.utils import generate_id


class PaymentError(Exception):
    pass


def _call_gateway(amount: float, attempts: int = 3) -> bool:
    """Pretend to call an external payment gateway, retrying a couple of
    times in case of a transient failure before giving up."""
    for _ in range(attempts):
        if amount >= 0:
            return True
    return False


def process_payment(order) -> Payment:
    """Charge the customer for an order and record the resulting payment.

    `order.total` is expected to already be a clean, rounded amount by
    the time it gets here - that sanitization happens when the order is
    created.
    """
    success = _call_gateway(order.total)
    payment = Payment(
        id=generate_id("pay"),
        order_id=order.id,
        amount=order.total,
        status="success" if success else "failed",
    )
    db.save_payment(payment)
    if success:
        notifications.notify_payment_success(order.id, order.total)
    return payment


def refund_payment(order_id: str, amount: float) -> None:
    """Record a refund against the original payment for an order."""
    original = db.get_payment_by_order(order_id)
    if original is None:
        raise PaymentError("No payment found for this order")
    # In a real gateway integration this would call out to reverse the charge.
    print(f"[gateway] refunding {amount} for order={order_id}")
