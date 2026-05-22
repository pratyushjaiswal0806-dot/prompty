from datetime import datetime, timezone

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from app.core.security import generate_api_key, get_key_prefix, hash_api_key
from app.core.settings import get_settings
from app.models import ApiKey, Organization, OrganizationSettings, Project, User


def get_session() -> Session:
    settings = get_settings()
    engine = create_engine(settings.database_url, pool_pre_ping=True, future=True)
    return sessionmaker(bind=engine, autocommit=False, autoflush=False)()


def ensure_org(session: Session) -> Organization:
    org = session.scalar(select(Organization).where(Organization.name == "Local PromptCompiler"))
    if org:
        return org
    org = Organization(name="Local PromptCompiler", plan="developer", billing_status="active")
    session.add(org)
    session.commit()
    session.refresh(org)
    return org


def ensure_user(session: Session, org_id: str) -> User:
    user = session.scalar(select(User).where(User.email == "dev@promptcompiler.local"))
    if user:
        return user
    user = User(organization_id=org_id, email="dev@promptcompiler.local", role="admin")
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def ensure_project(session: Session, org_id: str) -> Project:
    project = session.scalar(select(Project).where(Project.name == "Local Project"))
    if project:
        return project
    project = Project(organization_id=org_id, name="Local Project")
    session.add(project)
    session.commit()
    session.refresh(project)
    return project


def ensure_settings(session: Session, org_id: str) -> OrganizationSettings:
    settings = session.scalar(
        select(OrganizationSettings).where(OrganizationSettings.organization_id == org_id)
    )
    if settings:
        return settings
    settings = OrganizationSettings(
        organization_id=org_id,
        default_compression_mode="balanced",
        default_target_token_budget=4096,
        pinned_token_cap_ratio=0.9,
        zero_retention_enabled=False,
        layer2_eval_enabled=False,
        layer2_sample_rate=0.0,
        cache_enabled=True,
        policy_version=1,
        updated_at=datetime.now(timezone.utc),
    )
    session.add(settings)
    session.commit()
    session.refresh(settings)
    return settings


def create_api_key(session: Session, org_id: str, project_id: str) -> tuple[ApiKey, str]:
    settings = get_settings()
    raw_key = generate_api_key(prefix="pc_dev_")
    key_prefix = get_key_prefix(raw_key, settings.api_key_prefix_length)
    key_hash = hash_api_key(raw_key, settings.api_key_pepper)

    api_key = ApiKey(
        organization_id=org_id,
        project_id=project_id,
        key_prefix=key_prefix,
        key_hash=key_hash,
        name="Local admin key",
        scopes=["admin", "analyze", "compile", "read_metrics"],
    )
    session.add(api_key)
    session.commit()
    session.refresh(api_key)
    return api_key, raw_key


def main() -> None:
    session = get_session()
    try:
        org = ensure_org(session)
        ensure_user(session, org.id)
        project = ensure_project(session, org.id)
        ensure_settings(session, org.id)
        api_key, raw_key = create_api_key(session, org.id, project.id)

        print("Development seed complete.")
        print(f"Organization: {org.name} ({org.id})")
        print(f"Project: {project.name} ({project.id})")
        print(f"API key ID: {api_key.id}")
        print(f"API key (copy once): {raw_key}")
        print("Add to apps/web/.env.local as NEXT_PUBLIC_DEV_API_KEY.")
    finally:
        session.close()


if __name__ == "__main__":
    main()
