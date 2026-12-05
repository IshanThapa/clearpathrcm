import logging
import time

from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from .config import settings

log = logging.getLogger(__name__)


def _build_engine():
    url = make_url(settings.database_url)
    connect_args: dict[str, object] = {}

    if url.host and url.host.endswith((".supabase.co", ".supabase.com")) and "sslmode" not in url.query:
        connect_args["sslmode"] = "require"

    # PgBouncer transaction mode (Supabase port 6543) does not support psycopg3 prepared statements.
    if url.port == 6543:
        connect_args["prepare_threshold"] = None

    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=5,
        connect_args=connect_args,
    )


engine = _build_engine()
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _enable_rls() -> None:
    if engine.dialect.name != "postgresql":
        return
    with engine.begin() as conn:
        for table_name in Base.metadata.tables:
            conn.execute(text(f'ALTER TABLE "{table_name}" ENABLE ROW LEVEL SECURITY'))


def init_db(retries: int = 15, delay: float = 2.0) -> None:
    """Create tables, waiting for Postgres to accept connections first."""
    from . import models  # noqa: F401  (registers models on Base.metadata)

    for attempt in range(1, retries + 1):
        try:
            Base.metadata.create_all(bind=engine)
            _enable_rls()
            return
        except OperationalError:
            if attempt == retries:
                raise
            log.warning("Database not ready (attempt %d/%d), retrying...", attempt, retries)
            time.sleep(delay)


def db_is_healthy() -> bool:
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except OperationalError:
        return False
