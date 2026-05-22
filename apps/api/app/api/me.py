from fastapi import APIRouter

router = APIRouter()


@router.get("/v1/me")
def get_me():
    return {
        "user": "development-user",
        "organization": "local-dev-org",
    }
