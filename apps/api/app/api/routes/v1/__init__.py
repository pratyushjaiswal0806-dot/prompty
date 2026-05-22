from fastapi import APIRouter

from app.api.routes.v1 import analyze, api_keys, me, org_settings

router = APIRouter(prefix="/v1")

router.include_router(me.router, tags=["me"])
router.include_router(org_settings.router, tags=["settings"])
router.include_router(api_keys.router, tags=["api-keys"])
router.include_router(analyze.router, tags=["analyze"])
