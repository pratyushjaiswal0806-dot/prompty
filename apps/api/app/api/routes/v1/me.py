from fastapi import APIRouter, Depends

from app.api.deps import ApiKeyContext, get_api_key_context
from app.schemas.me import MeResponse

router = APIRouter()


@router.get("/me", response_model=MeResponse)
def get_me(context: ApiKeyContext = Depends(get_api_key_context)) -> MeResponse:
    return MeResponse(
        organization_id=context.organization.id,
        organization_name=context.organization.name,
        project_id=context.project.id,
        project_name=context.project.name,
        scopes=sorted(context.scopes),
    )
