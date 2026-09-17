"""
Thin API layer wiring routes to service calls.

This module doesn't run a real HTTP server - it maps route names to
handler functions so the rest of the codebase (and tests) can invoke
them uniformly.
"""

from app.api import (
    routes_discounts,
    routes_inventory,
    routes_orders,
    routes_payments,
    routes_refunds,
    routes_subscriptions,
)

ROUTES = {
    "orders.create": routes_orders.create_order,
    "orders.checkout": routes_orders.checkout,
    "orders.list_mine": routes_orders.list_my_orders,
    "payments.charge": routes_payments.charge_order,
    "subscriptions.create": routes_subscriptions.create_subscription,
    "subscriptions.renew": routes_subscriptions.renew,
    "subscriptions.cancel": routes_subscriptions.cancel,
    "discounts.apply": routes_discounts.apply_discount,
    "discounts.combine": routes_discounts.combine_discounts,
    "refunds.issue": routes_refunds.issue_refund,
    "inventory.restock": routes_inventory.restock,
    "inventory.low_stock": routes_inventory.low_stock_report,
}


def dispatch(route_name, ctx, **kwargs):
    """Look up and invoke a route handler by name."""
    handler = ROUTES.get(route_name)
    if handler is None:
        raise KeyError(f"Unknown route: {route_name}")
    return handler(ctx, **kwargs)
