"""
Inventory-related API endpoints (admin only).
"""

from app.auth import login_required, require_role
from app.services import inventory as inventory_service


@login_required
@require_role("admin")
def restock(ctx, product_id, quantity):
    """POST /inventory/<product_id>/restock"""
    inventory_service.restock(product_id, quantity)
    return {"product_id": product_id, "in_stock": inventory_service.get_stock(product_id)}


@login_required
@require_role("admin")
def low_stock_report(ctx, product_ids):
    """GET /inventory/low-stock"""
    return [pid for pid in product_ids if inventory_service.is_low_stock(pid)]
