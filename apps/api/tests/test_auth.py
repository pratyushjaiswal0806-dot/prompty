from datetime import datetime, timezone

from fastapi import status
from sqlalchemy.orm import Session

from app.core.security import get_key_prefix, hash_api_key
from app.core.settings import get_settings
from app.models import ApiKey, Organization, OrganizationSettings, Project


def seed_auth_data(
    db_session: Session,
    raw_key: str,
    scopes: list[str],
    revoked: bool = False,
) -> ApiKey:
    # 1. Create and flush the organization to get its ID
    organization = Organization(
        name="Test Org", plan="free", billing_status="active")
    db_session.add(organization)
    db_session.flush()

    # 2. Create and flush the project to get its ID
    project = Project(organization_id=organization.id, name="Test Project")
    db_session.add(project)
    db_session.flush()

    # 3. Create settings
    settings = OrganizationSettings(organization_id=organization.id)
    db_session.add(settings)

    # 4. Create the API key
    cfg = get_settings()
    api_key = ApiKey(
        organization_id=organization.id,
        project_id=project.id,
        key_prefix=get_key_prefix(raw_key, cfg.api_key_prefix_length),
        key_hash=hash_api_key(raw_key, cfg.api_key_pepper),
        name="Test Key",
        scopes=scopes,
        revoked_at=datetime.now(timezone.utc) if revoked else None,
    )
    db_session.add(api_key)

    # 5. Commit everything as a single transaction
    db_session.commit()
    db_session.refresh(api_key)
    return api_key


def test_auth_success(client, db_session):
    raw_key = "pc_test_success"
    seed_auth_data(db_session, raw_key, scopes=["admin", "analyze"])
    response = client.get(
        "/v1/me", headers={"Authorization": f"Bearer {raw_key}"})
    assert response.status_code == status.HTTP_200_OK
    payload = response.json()
    assert payload["organization_name"] == "Test Org"
    assert "admin" in payload["scopes"]


def test_auth_missing_key(client):
    response = client.get("/v1/me")
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_auth_invalid_key(client, db_session):
    seed_auth_data(db_session, "pc_test_valid", scopes=["admin"])
    response = client.get(
        "/v1/me", headers={"Authorization": "Bearer pc_invalid"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_auth_revoked_key(client, db_session):
    raw_key = "pc_test_revoked"
    seed_auth_data(db_session, raw_key, scopes=["admin"], revoked=True)
    response = client.get(
        "/v1/me", headers={"Authorization": f"Bearer {raw_key}"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_auth_insufficient_scope(client, db_session):
    raw_key = "pc_test_readonly"
    seed_auth_data(db_session, raw_key, scopes=["read_metrics"])
    response = client.post(
        "/v1/admin/api-keys",
        headers={"Authorization": f"Bearer {raw_key}"},
        json={"name": "child-key", "scopes": ["read_metrics"]},
    )
    assert response.status_code == status.HTTP_403_FORBIDDEN
