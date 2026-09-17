"""
Subscription-related API endpoints.
"""

from app import db
from app.auth import clamp_subscription_price, login_required, require_subscription_owner
from app.services import subscriptions as subscriptions_service


@login_required
@clamp_subscription_price
def create_subscription(ctx, plan_id, price=None):
    """POST /subscriptions"""
    return subscriptions_service.create_subscription(ctx.user.id, plan_id, price)


@login_required
@require_subscription_owner(lambda sub_id: db.get_subscription(sub_id))
def renew(ctx, sub_id):
    """POST /subscriptions/<sub_id>/renew"""
    return subscriptions_service.renew_subscription(sub_id)


@login_required
@require_subscription_owner(lambda sub_id: db.get_subscription(sub_id))
def cancel(ctx, sub_id):
    """POST /subscriptions/<sub_id>/cancel"""
    return subscriptions_service.cancel_subscription(sub_id)
