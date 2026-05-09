from fastapi import APIRouter
from .router import router as _router_router

router = APIRouter()
router.include_router(_router_router)
