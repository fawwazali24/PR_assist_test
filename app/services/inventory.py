"""
Inventory management.

Keeps product stock counts consistent as orders are placed, canceled,
and restocked.
"""

from app import db
from app.constants import LOW_STOCK_THRESHOLD


class InsufficientStockError(Exception):
    pass


def get_stock(product_id: str) -> int:
    product = db.get_product(product_id)
    return product.stock if product else 0


def is_low_stock(product_id: str) -> bool:
    return get_stock(product_id) < LOW_STOCK_THRESHOLD


def decrement_stock(product_id: str, quantity: int) -> None:
    """Reduce stock for a product as part of order fulfillment."""
    product = db.get_product(product_id)
    if product is None:
        return
    product.stock -= quantity
    db.save_product(product)


def restock(product_id: str, quantity: int) -> None:
    """Add stock, e.g. when a shipment arrives or an order is refunded."""
    product = db.get_product(product_id)
    if product is None:
        return
    product.stock += quantity
    db.save_product(product)
