"""
Order lifecycle: creation and checkout.
"""

from app import db
from app.constants import TAX_RATE
from app.models import Order, OrderItem
from app.services import inventory, payments
from app.utils import calculate_total_with_tax, generate_id


class OrderError(Exception):
    pass


def create_order(user_id: str, items: list) -> Order:
    """Create a pending order from a list of (product_id, quantity) tuples.

    Quantities are expected to already be validated/clamped by the API
    layer before reaching this function.
    """
    order_items = []
    subtotal = 0.0
    for product_id, quantity in items:
        product = db.get_product(product_id)
        if product is None:
            raise OrderError(f"Unknown product: {product_id}")
        order_items.append(OrderItem(product_id, quantity, product.price))
        subtotal += product.price * quantity

    total = calculate_total_with_tax(subtotal, TAX_RATE)

    order = Order(id=generate_id("ord"), user_id=user_id, items=order_items, total=total)
    db.save_order(order)
    return order


def checkout(order_id: str):
    """Charge for an order, then fulfill it by reserving inventory.

    Returns the resulting payment record. Inventory is only reserved
    once the charge succeeds, so a declined card never ties up stock.
    """
    order = db.get_order(order_id)
    if order is None:
        raise OrderError("Order not found")

    payment = payments.process_payment(order)

    if payment.status == "success":
        order.status = "paid"
        for item in order.items:
            inventory.decrement_stock(item.product_id, item.quantity)
    else:
        order.status = "payment_failed"
    db.save_order(order)

    return payment
