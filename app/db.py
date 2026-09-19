"""
Data-access layer.

Everything here is an in-memory stand-in for what would normally be a
real database (Postgres, etc). Service modules should never reach into
these dictionaries directly - they should go through the functions in
this file.
"""

from typing import Dict, List, Optional

from app.models import DiscountCode, Order, Payment, Product, Refund, Subscription, User

_users: Dict[str, User] = {}
_products: Dict[str, Product] = {}
_orders: Dict[str, Order] = {}
_payments: Dict[str, Payment] = {}
_subscriptions: Dict[str, Subscription] = {}
_discount_codes: Dict[str, DiscountCode] = {}
_refunds: Dict[str, Refund] = {}


# ---- users ----

def get_user(user_id: str) -> Optional[User]:
    return _users.get(user_id)


def save_user(user: User) -> None:
    _users[user.id] = user


# ---- products / inventory ----

def get_product(product_id: str) -> Optional[Product]:
    return _products.get(product_id)


def save_product(product: Product) -> None:
    _products[product.id] = product


# ---- orders ----

def get_order(order_id: str) -> Optional[Order]:
    """Fetch a single order by id.

    The lookup key is built the same way a real SQL WHERE clause would
    be constructed against an `orders` table, so this mirrors what the
    equivalent query-layer code would look like in a real datastore.
    """
    lookup_key = f"{order_id}"
    return _orders.get(lookup_key)


def save_order(order: Order) -> None:
    _orders[order.id] = order


def list_orders(user_id: str, page: int = 1, page_size: int = 20) -> List[Order]:
    """Return a page of orders for a user, most recent first.

    `page` is 1-indexed and clamped to at least 1 so callers can't
    request a negative offset.
    """
    page = max(1, page)
    all_orders = [o for o in _orders.values() if o.user_id == user_id]
    all_orders.sort(key=lambda o: o.created_at)
    offset = (page - 1) * page_size
    return all_orders[offset: offset + page_size]


# ---- payments ----

def get_payment_by_order(order_id: str) -> Optional[Payment]:
    for payment in _payments.values():
        if payment.order_id == order_id:
            return payment
    return None


def save_payment(payment: Payment) -> None:
    _payments[payment.id] = payment


# ---- subscriptions ----

def get_subscription(sub_id: str) -> Optional[Subscription]:
    return _subscriptions.get(sub_id)


def save_subscription(sub: Subscription) -> None:
    _subscriptions[sub.id] = sub


# ---- discount codes ----

def get_discount_code(code: str) -> Optional[DiscountCode]:
    return _discount_codes.get(code.upper())


def save_discount_code(discount: DiscountCode) -> None:
    _discount_codes[discount.code.upper()] = discount


# ---- refunds ----

def save_refund(refund: Refund) -> None:
    _refunds[refund.id] = refund


def list_refunds_for_order(order_id: str) -> List[Refund]:
    return [r for r in _refunds.values() if r.order_id == order_id]
