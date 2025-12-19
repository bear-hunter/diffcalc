"""Init file for routers module."""
from .derivatives import router as derivatives_router
from .integrals import router as integrals_router
from .analysis import router as analysis_router

__all__ = [
    "derivatives_router",
    "integrals_router", 
    "analysis_router",
]
