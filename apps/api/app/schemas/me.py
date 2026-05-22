from pydantic import BaseModel


class MeResponse(BaseModel):
    organization_id: str
    organization_name: str
    project_id: str
    project_name: str
    scopes: list[str]
