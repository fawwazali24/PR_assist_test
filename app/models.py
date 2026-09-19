"""
Core data models for the SaaS storefront.

These are plain dataclasses used across the data-access layer and the
service layer. They intentionally carry no business logic of their own;
rules live in validators.py and the individual service modules.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class User:
    id: str
    email: str
    role: str = "customer"  # "customer" or "admin"


@dataclass
class Product:
    id: str
    name: str
    price: float
    stock: int


@dataclass
class OrderItem:
    product_id: str
    quantity: int
    unit_price: float


@dataclass
class Order:
    id: str
    user_id: str
    items: List[OrderItem]
    total: float = 0.0
    status: str = "pending"  # pending -> paid -> fulfilled -> refunded
    created_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Payment:
    id: str
    order_id: str
    amount: float
    status: str = "success"  # success or failed
    created_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Subscription:
    id: str
    user_id: str
    plan_id: str
    price: float
    status: str = "active"  # active, canceled, trialing
    renewed_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class DiscountCode:
    code: str
    percent_off: int = 0
    amount_off: Optional[float] = None  # flat discount in dollars, if set


@dataclass
class Refund:
    id: str
    order_id: str
    amount: float
    reason: str
    created_at: datetime = field(default_factory=datetime.utcnow)
