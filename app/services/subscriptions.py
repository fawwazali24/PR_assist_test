"""
Subscription lifecycle: creation, renewal, and cancellation.
"""

from datetime import datetime

from app import db
from app.models import Subscription
from app.services import payments
from app.utils import calculate_total_with_tax, generate_id


class SubscriptionError(Exception):
    pass


def create_subscription(user_id: str, plan_id: str, price: float) -> Subscription:
    sub = Subscription(id=generate_id("sub"), user_id=user_id, plan_id=plan_id, price=price)
    db.save_subscription(sub)
    return sub


def renew_subscription(sub_id: str):
    """Charge the customer for another billing cycle and bump renewed_at."""
    sub = db.get_subscription(sub_id)
    if sub is None:
        raise SubscriptionError("Subscription not found")
    if sub.status != "active":
        raise SubscriptionError("Cannot renew a subscription that is not active")

    billed_amount = calculate_total_with_tax(sub.price)

    fake_order = type("BillingLineItem", (), {"id": sub.id, "total": billed_amount})()
    payment = payments.process_payment(fake_order)

    sub.renewed_at = datetime.utcnow()
    db.save_subscription(sub)
    return payment


def cancel_subscription(sub_id: str):
    sub = db.get_subscription(sub_id)
    if sub is None:
        raise SubscriptionError("Subscription not found")
    sub.status = "canceled"
    db.save_subscription(sub)
    return sub
