"""SQLAlchemy ORM models for IDEAINTEL."""

import uuid
from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import relationship

from .database import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class AnalysisRecord(Base):
    __tablename__ = "analyses"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    idea_name = Column(String(200), nullable=True)
    idea_description = Column(Text, nullable=False)
    problem_being_solved = Column(Text, nullable=True)
    target_audience = Column(String(300), nullable=True)
    domain = Column(String(100), nullable=False, default="Other")
    location = Column(String(100), nullable=False, default="Global")
    development_scale = Column(String(100), nullable=False, default="Minimum Viable Product (MVP)")
    is_demo_mode = Column(Boolean, nullable=False, default=False)
    analysis_result = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)

    sources = relationship("SourceRecord", back_populates="analysis", cascade="all, delete-orphan")


class SourceRecord(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True, autoincrement=True)
    analysis_id = Column(String(36), ForeignKey("analyses.id", ondelete="CASCADE"), nullable=False)
    title = Column(String(500), nullable=False)
    publisher = Column(String(200), nullable=True)
    url = Column(String(1000), nullable=False)
    publication_date = Column(String(50), nullable=True)
    date_accessed = Column(String(50), nullable=False)
    section_supported = Column(String(200), nullable=False)

    analysis = relationship("AnalysisRecord", back_populates="sources")


class IdeaVersionRecord(Base):
    __tablename__ = "idea_versions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    parent_analysis_id = Column(String(36), ForeignKey("analyses.id", ondelete="CASCADE"), nullable=False)
    child_analysis_id = Column(String(36), ForeignKey("analyses.id", ondelete="CASCADE"), nullable=False)
    original_description = Column(Text, nullable=False)
    modified_description = Column(Text, nullable=False)
    changes_summary = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=_utcnow)
