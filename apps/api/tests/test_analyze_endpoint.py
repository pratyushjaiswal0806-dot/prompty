from datetime import datetime, timezone

from fastapi import status
from sqlalchemy.orm import Session

from app.core.security import get_key_prefix, hash_api_key
from app.core.settings import get_settings
from app.models import ApiKey, Organization, OrganizationSettings, Project, PromptComponent


def seed_auth_data(db_session: Session, raw_key: str) -> None:
    organization = Organization(
        name="Analyze Org", plan="free", billing_status="active")
    db_session.add(organization)
    db_session.flush()

    project = Project(organization_id=organization.id, name="Analyze Project")
    db_session.add(project)
    db_session.flush()

    db_session.add(OrganizationSettings(organization_id=organization.id))

    cfg = get_settings()
    api_key = ApiKey(
        organization_id=organization.id,
        project_id=project.id,
        key_prefix=get_key_prefix(raw_key, cfg.api_key_prefix_length),
        key_hash=hash_api_key(raw_key, cfg.api_key_pepper),
        name="Analyze Key",
        scopes=["analyze"],
        revoked_at=None,
        last_used_at=datetime.now(timezone.utc),
    )
    db_session.add(api_key)
    db_session.commit()


def test_analyze_endpoint_returns_components(client, db_session):
    raw_key = "pc_test_analyze"
    seed_auth_data(db_session, raw_key)

    payload = {
        "provider": "openai",
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "hello @pin"}],
        "target_token_budget": 100,
    }

    response = client.post(
        "/v1/analyze",
        headers={"Authorization": f"Bearer {raw_key}"},
        json=payload,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["trace_id"]
    assert data["total_tokens"] > 0
    assert data["pinned_tokens"] > 0
    assert data["components"]

    components = (
        db_session.query(PromptComponent)
        .filter(PromptComponent.trace_id == data["trace_id"])
        .all()
    )
    assert len(components) == 1
