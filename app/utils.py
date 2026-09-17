"""Small shared helpers used across services."""

import uuid


def generate_id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:12]}"


def calculate_total_with_tax(amount: float, tax_rate: float = 0.08) -> float:
    """Apply sales tax to a base amount.

    Callers that care about the official tax policy should pass
    `constants.TAX_RATE` explicitly; the default here just keeps this
    helper usable on its own in quick scripts and tests.
    """
    return round(amount * (1 + tax_rate), 2)


def format_currency(amount: float, currency: str = "USD") -> str:
    return f"{amount:.2f} {currency}"
