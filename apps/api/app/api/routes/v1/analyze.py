from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.analysis.service import analyze_prompt
from app.api.deps import ApiKeyContext, require_scopes
from app.db.session import get_db
from app.schemas.analyze import AnalyzeRequest, AnalyzeResponse

router = APIRouter(prefix="/analyze")


@router.post("", response_model=AnalyzeResponse)
def analyze(
    payload: AnalyzeRequest,
    context: ApiKeyContext = Depends(require_scopes("analyze")),
    db: Session = Depends(get_db),
) -> AnalyzeResponse:
    return analyze_prompt(
        request=payload,
        organization_id=context.organization.id,
        project_id=context.project.id,
        db=db,
    )
