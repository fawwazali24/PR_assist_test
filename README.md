# SaaS Storefront Backend (fixture project)

A small layered backend for a fictional e-commerce/subscription SaaS product.

```
app/
  models.py           data models
  db.py                in-memory data-access layer
  validators.py        business-rule validators/sanitizers
  auth.py               auth decorators
  utils.py              shared helpers
  services/
    inventory.py
    payments.py
    discounts.py
    orders.py
    subscriptions.py
    refunds.py
    notifications.py
  api/
    routes_orders.py
    routes_payments.py
    routes_subscriptions.py
    routes_discounts.py
    routes_refunds.py
    routes_inventory.py
    app.py             route dispatcher
```

Routes are plain functions taking a `RequestContext` as their first
argument; there is no real HTTP server wired up, `app/api/app.py`
just dispatches by route name.
