"""Shared request context object used by all route handlers."""

from dataclasses import dataclass
from typing import Optional

from app.models import User


@dataclass
class RequestContext:
    user: Optional[User]
