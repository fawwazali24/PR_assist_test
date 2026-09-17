"""
Order-related API endpoints.
"""

from app import db
from app.auth import login_required, require_order_owner
from app.services import orders as orders_service
from app.validators import sanitize_amount, validate_quantity


@login_required
def create_order(ctx, items):
    """POST /orders

    `items` is a list of (product_id, quantity) tuples from the request body.
    """
    clamped_items = [(pid, validate_quantity(qty)) for pid, qty in items]
    order = orders_service.create_order(ctx.user.id, clamped_items)
    order.total = sanitize_amount(order.total)
    db.save_order(order)
    return order


@login_required
@require_order_owner(lambda order_id: db.get_order(order_id))
def checkout(ctx, order_id):
    """POST /orders/<order_id>/checkout"""
    return orders_service.checkout(order_id)


@login_required
def list_my_orders(ctx, page=1, page_size=20):
    """GET /orders?page=&page_size="""
    return db.list_orders(ctx.user.id, page=page, page_size=page_size)
