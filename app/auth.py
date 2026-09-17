"""
Auth decorators shared by the API layer.

Handlers in app/api/* are expected to receive a `ctx` object as their
first argument, carrying the authenticated user (or None).
"""

from functools import wraps


class AuthError(Exception):
    pass


def login_required(handler):
    """Reject the request unless a user is attached to the context."""
    @wraps(handler)
    def wrapper(ctx, *args, **kwargs):
        if ctx.user is None:
            raise AuthError("Authentication required")
        return handler(ctx, *args, **kwargs)
    return wrapper


def require_role(role):
    """Reject the request unless the current user has the given role."""
    def decorator(handler):
        @wraps(handler)
        def wrapper(ctx, *args, **kwargs):
            if ctx.user is None or ctx.user.role != role:
                raise AuthError(f"Requires role: {role}")
            return handler(ctx, *args, **kwargs)
        return wrapper
    return decorator


def require_order_owner(get_order_fn):
    """Ensure the current user owns the order referenced by the request.

    `get_order_fn` is called with the handler's own arguments so it can
    look up the relevant order regardless of the wrapped handler's
    specific signature. Admins are always allowed through.
    """
    def decorator(handler):
        @wraps(handler)
        def wrapper(ctx, *args, **kwargs):
            order = get_order_fn(*args, **kwargs)
            is_owner = order is not None and ctx.user is not None and order.user_id == ctx.user.id
            is_admin = ctx.user is not None and ctx.user.role == "admin"
            if not (is_owner or is_admin):
                raise AuthError("You do not have access to this order")
            return handler(ctx, *args, **kwargs)
        return wrapper
    return decorator


def require_subscription_owner(get_sub_fn):
    """Ensure the current user owns the subscription referenced by the request."""
    def decorator(handler):
        @wraps(handler)
        def wrapper(ctx, *args, **kwargs):
            sub = get_sub_fn(*args, **kwargs)
            is_owner = sub is not None and ctx.user is not None and sub.user_id == ctx.user.id
            is_admin = ctx.user is not None and ctx.user.role == "admin"
            if not (is_owner or is_admin):
                raise AuthError("You do not have access to this subscription")
            return handler(ctx, *args, **kwargs)
        return wrapper
    return decorator


def clamp_subscription_price(handler):
    """Re-clamp any subscription price passed through the API to a sane
    range before it reaches the service layer, regardless of what the
    client sent."""
    from app.validators import validate_subscription_price

    @wraps(handler)
    def wrapper(ctx, *args, **kwargs):
        if kwargs.get("price") is not None:
            kwargs["price"] = validate_subscription_price(kwargs["price"])
        return handler(ctx, *args, **kwargs)
    return wrapper
