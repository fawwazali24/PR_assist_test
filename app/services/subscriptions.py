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


def renew_subscription(sub_id: str, prorate: bool = False):
    """Charge the customer for another billing cycle and bump renewed_at.

    When `prorate` is True and the subscription is being renewed before
    its normal 30-day cycle is up, the charge is scaled down to reflect
    the unused portion of the current cycle.
    """
    sub = db.get_subscription(sub_id)
    if sub is None:
        raise SubscriptionError("Subscription not found")
    if sub.status != "active":
        raise SubscriptionError("Cannot renew a subscription that is not active")

    price = sub.price
    if prorate:
        days_into_cycle = (datetime.utcnow() - sub.renewed_at).days
        unused_fraction = max(0.0, (30 - days_into_cycle) / 30)
        price = round(price * (1 - unused_fraction), 2)

    billed_amount = calculate_total_with_tax(price)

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
