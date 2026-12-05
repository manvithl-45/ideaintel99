"""SQLite + SQLAlchemy database setup with graceful fallback."""

import logging
from contextlib import contextmanager
from typing import Generator, Optional

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from .config import get_settings

logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    pass


_engine = None
_SessionLocal = None


def init_db() -> bool:
    """Initialize database engine and create tables. Returns True on success."""
    global _engine, _SessionLocal
    try:
        settings = get_settings()
        connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}
        _engine = create_engine(settings.database_url, connect_args=connect_args, future=True)
        _SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=_engine)
        from . import models  # noqa: F401
        Base.metadata.create_all(bind=_engine)
        return True
    except Exception as exc:
        logger.warning("Database initialization failed; continuing without persistence: %s", exc)
        _engine = None
        _SessionLocal = None
        return False


@contextmanager
def get_db_session() -> Generator[Optional[Session], None, None]:
    """Yield a SQLAlchemy session or None if DB is unavailable."""
    if _SessionLocal is None:
        yield None
        return
    db = _SessionLocal()
    try:
        yield db
        db.commit()
    except Exception as exc:
        db.rollback()
        logger.warning("Database session error: %s", exc)
    finally:
        db.close()
