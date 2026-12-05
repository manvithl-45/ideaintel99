"""API endpoints for analysis, cost estimation, idea evolution, and history."""

import asyncio
import logging
import uuid
from typing import Dict, List

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlalchemy import desc

from ..database import get_db_session
from ..models import AnalysisRecord
from ..schemas import (
    AnalysisHistorySummary,
    AnalysisJobStatus,
    AnalysisStageStatus,
    AnalyzeRequest,
    CapitalEstimationSection,
    EstimateCostRequest,
    EvolutionComparison,
    EvolveRequest,
    FullAnalysisReport,
)
from ..services.analyzer import run_full_analysis, run_idea_evolution
from ..services.capital_engine import calculate_capital_estimate

logger = logging.getLogger(__name__)
router = APIRouter()

STAGE_NAMES = [
    "Understanding your idea",
    "Searching existing implementations",
    "Analyzing success and failure cases",
    "Identifying improvement opportunities",
    "Estimating capital",
    "Evaluating future scope",
    "Preparing your report",
]

# In-memory job tracker for real stage-by-stage progress updates
_JOBS: Dict[str, AnalysisJobStatus] = {}


def _create_job() -> str:
    job_id = str(uuid.uuid4())
    _JOBS[job_id] = AnalysisJobStatus(
        job_id=job_id,
        status="running",
        current_stage=1,
        stages=[
            AnalysisStageStatus(stage_number=i + 1, stage_name=name, status="pending")
            for i, name in enumerate(STAGE_NAMES)
        ],
    )
    return job_id


async def _execute_job(job_id: str, req: AnalyzeRequest) -> None:
    job = _JOBS.get(job_id)
    if not job:
        return

    def on_stage(stage_num: int, status: str) -> None:
        job.current_stage = stage_num
        for st in job.stages:
            if st.stage_number == stage_num:
                st.status = status  # type: ignore[assignment]

    try:
        report = await run_full_analysis(req, on_stage=on_stage)
        job.analysis_id = report.id
        job.status = "completed"
        for st in job.stages:
            st.status = "completed"
    except Exception as exc:
        logger.exception("Background analysis job %s failed", job_id)
        job.status = "failed"
        job.error = "Analysis encountered an unexpected error. Please try again."


@router.post("/analyze", response_model=FullAnalysisReport)
async def analyze_idea(req: AnalyzeRequest) -> FullAnalysisReport:
    """Synchronously analyze an idea and return the full structured report."""
    try:
        return await run_full_analysis(req)
    except Exception as exc:
        logger.exception("POST /analyze failed")
        raise HTTPException(status_code=500, detail="Unable to complete analysis right now.") from exc


@router.post("/analyze/start", response_model=AnalysisJobStatus)
async def start_analysis_job(req: AnalyzeRequest, background_tasks: BackgroundTasks) -> AnalysisJobStatus:
    """Start an asynchronous analysis job so the UI can track real stage-by-stage progress."""
    job_id = _create_job()
    background_tasks.add_task(_execute_job, job_id, req)
    return _JOBS[job_id]


@router.get("/analyze/status/{job_id}", response_model=AnalysisJobStatus)
async def get_analysis_job_status(job_id: str) -> AnalysisJobStatus:
    """Return real stage-by-stage progress for a running or completed analysis job."""
    job = _JOBS.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Analysis job not found.")
    return job


@router.post("/estimate-cost", response_model=CapitalEstimationSection)
async def estimate_cost(req: EstimateCostRequest) -> CapitalEstimationSection:
    """Programmatically calculate capital estimates for a given scope and market."""
    return calculate_capital_estimate(
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
        team_size=req.team_size,
        requires_hardware_iot=req.requires_hardware_iot,
        requires_ai_apis=req.requires_ai_apis,
        requires_regulatory_compliance=req.requires_regulatory_compliance,
    )


@router.post("/evolve", response_model=EvolutionComparison)
async def evolve_idea(req: EvolveRequest) -> EvolutionComparison:
    """Re-analyze a modified idea and return a before-and-after comparison."""
    try:
        return await run_idea_evolution(req)
    except Exception as exc:
        logger.exception("POST /evolve failed")
        raise HTTPException(status_code=500, detail="Unable to evolve idea right now.") from exc


@router.get("/history", response_model=List[AnalysisHistorySummary])
async def list_history(
    q: str = Query(default="", max_length=200),
    limit: int = Query(default=30, ge=1, le=100),
) -> List[AnalysisHistorySummary]:
    """Return previously stored analysis reports, optionally filtered by search query."""
    with get_db_session() as db:
        if db is None:
            return []
        query = db.query(AnalysisRecord).order_by(desc(AnalysisRecord.created_at))
        records = query.limit(limit).all()
        results: List[AnalysisHistorySummary] = []
        q_lower = q.strip().lower()
        for rec in records:
            if q_lower:
                haystack = f"{rec.idea_name or ''} {rec.idea_description} {rec.domain}".lower()
                if q_lower not in haystack:
                    continue
            results.append(
                AnalysisHistorySummary(
                    id=rec.id,
                    idea_name=rec.idea_name,
                    idea_description=rec.idea_description,
                    domain=rec.domain,
                    location=rec.location,
                    development_scale=rec.development_scale,
                    is_demo_mode=rec.is_demo_mode,
                    created_at=rec.created_at.isoformat() if rec.created_at else "",
                )
            )
        return results


@router.get("/history/{analysis_id}", response_model=FullAnalysisReport)
async def get_history_report(analysis_id: str) -> FullAnalysisReport:
    """Return a specific stored analysis report by ID."""
    with get_db_session() as db:
        if db is None:
            raise HTTPException(status_code=503, detail="Database unavailable.")
        rec = db.query(AnalysisRecord).filter(AnalysisRecord.id == analysis_id).first()
        if not rec:
            raise HTTPException(status_code=404, detail="Analysis report not found.")
        return FullAnalysisReport.model_validate(rec.analysis_result)
