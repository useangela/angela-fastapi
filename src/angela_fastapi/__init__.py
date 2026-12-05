"""FastAPI integration for angela."""
from .integration import (
    create_stripe_webhook_router,
    angela_lifespan,
    get_client,
)

__all__ = [
    "create_stripe_webhook_router",
    "angela_lifespan",
    "get_client",
]
__version__ = "0.1.0"
