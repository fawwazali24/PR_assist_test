"""
Shared constants for pricing, discounts, refunds, and inventory rules.

These values represent business policy and should be treated as the
single source of truth wherever the corresponding rule is enforced.
"""

TAX_RATE = 0.07  # 7% flat sales tax applied to all orders

MAX_DISCOUNT_PERCENT = 50  # No single or combined discount may exceed this

MAX_REFUND_WINDOW_DAYS = 30  # Customers may request a refund within this window

LOW_STOCK_THRESHOLD = 5  # Below this quantity, a product is flagged as low stock

FREE_TRIAL_DAYS = 14  # Length of the free trial period for new subscriptions

CURRENCY = "USD"

DEFAULT_PAGE_SIZE = 20
