"""Orchestrates the 7-stage IDEAINTEL analysis and Idea Evolution workflows."""

import logging
import uuid
from datetime import datetime, timezone
from typing import Any, Callable, Dict, List, Optional

from ..config import get_settings
from ..database import get_db_session
from ..models import AnalysisRecord, IdeaVersionRecord, SourceRecord
from ..prompts.templates import (
    build_evolution_comparison_prompt,
    build_existing_and_competitors_prompt,
    build_improvements_and_future_prompt,
    build_success_and_failure_prompt,
    build_tech_market_risk_roadmap_prompt,
    build_understanding_and_queries_prompt,
)
from ..schemas import (
    AnalyzeRequest,
    CompetitorAnalysisSection,
    EvolutionComparison,
    EvolveRequest,
    ExistingImplementationsSection,
    FailureAnalysisSection,
    FinalRecommendationSection,
    FullAnalysisReport,
    FutureScopeSection,
    IdeaOverview,
    ImplementationRoadmapSection,
    ImprovementOpportunitiesSection,
    MarketFeasibilitySection,
    RiskAnalysisSection,
    SourceReference,
    SuccessAnalysisSection,
    TechnologyStackSection,
)
from .capital_engine import calculate_capital_estimate
from .demo_data import build_demo_report
from .gemini_service import generate_structured_json
from .tavily_service import search_tavily

logger = logging.getLogger(__name__)

ProgressCallback = Callable[[int, str], None]


def _safe_parse(schema_cls: Any, data: Optional[Dict[str, Any]], fallback: Any) -> Any:
    if not data or not isinstance(data, dict):
        return fallback
    try:
        return schema_cls.model_validate(data)
    except Exception as exc:
        logger.warning("Schema validation fallback for %s: %s", schema_cls.__name__, exc)
        return fallback


def _persist_report(report: FullAnalysisReport, req: AnalyzeRequest) -> None:
    try:
        with get_db_session() as db:
            if db is None:
                return
            record = AnalysisRecord(
                id=report.id,
                idea_name=report.idea_name,
                idea_description=report.idea_description,
                problem_being_solved=req.problem_being_solved,
                target_audience=req.target_audience,
                domain=report.domain,
                location=report.location,
                development_scale=report.development_scale,
                is_demo_mode=report.is_demo_mode,
                analysis_result=report.model_dump(),
            )
            db.add(record)
            for src in report.sources:
                db.add(
                    SourceRecord(
                        analysis_id=report.id,
                        title=src.title[:500],
                        publisher=(src.publisher or "Web")[:200],
                        url=src.url[:1000],
                        publication_date=src.publication_date,
                        date_accessed=src.date_accessed,
                        section_supported=src.section_supported[:200],
                    )
                )
    except Exception as exc:
        logger.warning("Failed to persist report %s: %s", report.id, exc)


async def run_full_analysis(
    req: AnalyzeRequest,
    on_stage: Optional[ProgressCallback] = None,
) -> FullAnalysisReport:
    """
    Execute the 7-stage analysis pipeline:
      1. Understanding your idea
      2. Searching existing implementations
      3. Analyzing success and failure cases
      4. Identifying improvement opportunities
      5. Estimating capital
      6. Evaluating future scope (and tech/market/risk/roadmap)
      7. Preparing your report
    """
    settings = get_settings()
    report_id = str(uuid.uuid4())

    def notify(stage: int, status: str) -> None:
        if on_stage:
            on_stage(stage, status)

    # Check if live keys are configured; if not, run Demo Mode cleanly through the stages
    if not settings.has_live_ai:
        reason = (
            "GEMINI_API_KEY is not configured. Showing clearly-labelled Demo Mode sample analysis. "
            "Add GEMINI_API_KEY and TAVILY_API_KEY in .env for live AI & web research."
        )
        for s in range(1, 8):
            notify(s, "in_progress")
            notify(s, "completed")
        report = build_demo_report(report_id, req, reason)
        _persist_report(report, req)
        return report

    # Stage 1: Understanding your idea
    notify(1, "in_progress")
    stage1_prompt = build_understanding_and_queries_prompt(
        idea_name=req.idea_name or "",
        idea_description=req.idea_description,
        problem=req.problem_being_solved or "",
        target_audience=req.target_audience or "",
        domain=req.domain,
        location=req.location,
        scale=req.development_scale,
    )
    stage1_data = await generate_structured_json(stage1_prompt)
    if not stage1_data:
        # Graceful fallback to Demo Mode if Gemini fails
        reason = "Live AI request did not return a valid response; falling back to Demo Mode."
        for s in range(1, 8):
            notify(s, "completed")
        report = build_demo_report(report_id, req, reason)
        _persist_report(report, req)
        return report

    demo_fallback = build_demo_report(report_id, req, "Partial fallback")
    overview = _safe_parse(IdeaOverview, stage1_data.get("overview"), demo_fallback.overview)
    search_queries: List[str] = stage1_data.get("search_queries") or [
        f"{overview.idea_title} existing companies startups",
        f"{overview.idea_title} case study failure challenges",
        f"{req.domain} {req.location} similar platforms",
    ]
    req_hw = bool(stage1_data.get("requires_hardware_iot", False))
    req_ai = bool(stage1_data.get("requires_ai_apis", True))
    req_reg = bool(stage1_data.get("requires_regulatory_compliance", False))
    notify(1, "completed")

    # Stage 2: Searching existing implementations
    notify(2, "in_progress")
    evidence = await search_tavily(search_queries[:4], max_results_per_query=4)
    stage2_prompt = build_existing_and_competitors_prompt(
        overview=overview.model_dump(),
        location=req.location,
        evidence=evidence,
    )
    stage2_data = await generate_structured_json(stage2_prompt) or {}
    existing_impls = _safe_parse(
        ExistingImplementationsSection,
        stage2_data.get("existing_implementations"),
        ExistingImplementationsSection(
            summary_note="No sufficiently similar implementation was identified in the available research.",
            implementations=[],
        ),
    )
    competitor_analysis = _safe_parse(
        CompetitorAnalysisSection,
        stage2_data.get("competitor_analysis"),
        CompetitorAnalysisSection(summary="Insufficient competitor evidence retrieved.", competitors=[]),
    )
    notify(2, "completed")

    # Stage 3: Analyzing success and failure cases
    notify(3, "in_progress")
    stage3_prompt = build_success_and_failure_prompt(
        overview=overview.model_dump(),
        evidence=evidence,
    )
    stage3_data = await generate_structured_json(stage3_prompt) or {}
    success_analysis = _safe_parse(
        SuccessAnalysisSection,
        stage3_data.get("success_analysis"),
        SuccessAnalysisSection(summary="Insufficient verified success evidence retrieved.", cases=[]),
    )
    failure_analysis = _safe_parse(
        FailureAnalysisSection,
        stage3_data.get("failure_analysis"),
        FailureAnalysisSection(summary="No reliable failure case was identified in the available research.", cases=[]),
    )
    notify(3, "completed")

    # Stage 4: Identifying improvement opportunities (+ Future Scope)
    notify(4, "in_progress")
    stage4_prompt = build_improvements_and_future_prompt(
        overview=overview.model_dump(),
        existing_summary=existing_impls.summary_note,
        failure_summary=failure_analysis.summary,
        location=req.location,
    )
    stage4_data = await generate_structured_json(stage4_prompt) or {}
    improvements = _safe_parse(
        ImprovementOpportunitiesSection,
        stage4_data.get("improvement_opportunities"),
        demo_fallback.improvement_opportunities,
    )
    future_scope = _safe_parse(
        FutureScopeSection,
        stage4_data.get("future_scope"),
        demo_fallback.future_scope,
    )
    notify(4, "completed")

    # Stage 5: Estimating capital (programmatic Python engine)
    notify(5, "in_progress")
    capital_est = calculate_capital_estimate(
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
        requires_hardware_iot=req_hw,
        requires_ai_apis=req_ai,
        requires_regulatory_compliance=req_reg,
    )
    notify(5, "completed")

    # Stage 6: Evaluating future scope, tech stack, market, risk, roadmap & final recommendation
    notify(6, "in_progress")
    stage6_prompt = build_tech_market_risk_roadmap_prompt(
        overview=overview.model_dump(),
        location=req.location,
        scale=req.development_scale,
        evidence=evidence,
    )
    stage6_data = await generate_structured_json(stage6_prompt) or {}
    tech_stack = _safe_parse(TechnologyStackSection, stage6_data.get("technology_stack"), demo_fallback.technology_stack)
    market_feas = _safe_parse(MarketFeasibilitySection, stage6_data.get("market_feasibility"), demo_fallback.market_feasibility)
    risk_analysis = _safe_parse(RiskAnalysisSection, stage6_data.get("risk_analysis"), demo_fallback.risk_analysis)
    roadmap = _safe_parse(ImplementationRoadmapSection, stage6_data.get("implementation_roadmap"), demo_fallback.implementation_roadmap)
    final_rec = _safe_parse(FinalRecommendationSection, stage6_data.get("final_recommendation"), demo_fallback.final_recommendation)
    notify(6, "completed")

    # Stage 7: Preparing your report
    notify(7, "in_progress")
    sources = [
        SourceReference(
            title=item.get("title", "Source"),
            publisher=item.get("publisher", "Web"),
            url=item.get("url", ""),
            publication_date=item.get("publication_date"),
            date_accessed=item.get("date_accessed", datetime.now(timezone.utc).strftime("%Y-%m-%d")),
            section_supported="Existing Implementations, Market & Risk Research",
        )
        for item in evidence
        if item.get("url")
    ]

    is_partial_demo = not settings.has_live_search
    demo_reason = (
        "TAVILY_API_KEY is not configured; AI analysis ran live without external web search results."
        if is_partial_demo
        else None
    )

    report = FullAnalysisReport(
        id=report_id,
        idea_name=req.idea_name or overview.idea_title,
        idea_description=req.idea_description,
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
        created_at=datetime.now(timezone.utc).isoformat(),
        is_demo_mode=is_partial_demo,
        demo_mode_reason=demo_reason,
        overview=overview,
        existing_implementations=existing_impls,
        success_analysis=success_analysis,
        failure_analysis=failure_analysis,
        competitor_analysis=competitor_analysis,
        improvement_opportunities=improvements,
        future_scope=future_scope,
        capital_estimation=capital_est,
        technology_stack=tech_stack,
        market_feasibility=market_feas,
        risk_analysis=risk_analysis,
        implementation_roadmap=roadmap,
        final_recommendation=final_rec,
        sources=sources,
    )
    _persist_report(report, req)
    notify(7, "completed")
    return report


async def run_idea_evolution(req: EvolveRequest) -> EvolutionComparison:
    """Re-analyze a modified idea and produce an objective before-and-after comparison."""
    analyze_req = AnalyzeRequest(
        idea_name=req.idea_name,
        idea_description=req.modified_idea_description,
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
    )
    updated_report = await run_full_analysis(analyze_req)

    # Compute original baseline capital for delta comparison
    orig_cap = calculate_capital_estimate(
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
    )
    new_cap = updated_report.capital_estimation
    delta = new_cap.total_initial_capital_expected - orig_cap.total_initial_capital_expected
    sign = "+" if delta >= 0 else ""
    capital_delta = (
        f"Expected initial capital: {new_cap.currency_symbol}{new_cap.total_initial_capital_expected:,.0f} "
        f"({sign}{new_cap.currency_symbol}{delta:,.0f} vs baseline {new_cap.currency_symbol}{orig_cap.total_initial_capital_expected:,.0f})."
    )

    settings = get_settings()
    comp_data = None
    if settings.has_live_ai:
        evidence = await search_tavily([req.modified_idea_description[:120]], max_results_per_query=4)
        comp_prompt = build_evolution_comparison_prompt(
            req.original_idea_description,
            req.modified_idea_description,
            evidence,
        )
        comp_data = await generate_structured_json(comp_prompt)

    if comp_data:
        key_changes = comp_data.get("key_changes_identified", [])
        new_opps = comp_data.get("new_opportunities", [])
        new_challs = comp_data.get("new_challenges", [])
        innov_assess = comp_data.get("innovation_assessment", "Evaluated against modified scope.")
    else:
        key_changes = [
            "Modified target scope/constraints from original submission.",
            f"Updated problem framing: {req.modified_idea_description[:140]}",
        ]
        new_opps = [
            "Narrower or better-defined niche can reduce initial go-to-market friction if validated with users.",
            "Potentially clearer differentiation against broad incumbents.",
        ]
        new_challs = [
            "Modified constraints may introduce new technical or operational complexity.",
            "Requires fresh validation with the updated target user segment.",
        ]
        innov_assess = (
            "Modifying an idea does not automatically increase innovation; value depends on whether "
            "the new constraints solve a sharper, verified user pain point."
        )

    # Persist version link if parent exists
    if req.original_analysis_id:
        try:
            with get_db_session() as db:
                if db is not None:
                    db.add(
                        IdeaVersionRecord(
                            parent_analysis_id=req.original_analysis_id,
                            child_analysis_id=updated_report.id,
                            original_description=req.original_idea_description,
                            modified_description=req.modified_idea_description,
                            changes_summary=key_changes,
                        )
                    )
        except Exception as exc:
            logger.warning("Failed to persist idea version link: %s", exc)

    return EvolutionComparison(
        original_idea=req.original_idea_description,
        modified_idea=req.modified_idea_description,
        key_changes_identified=key_changes,
        new_opportunities=new_opps,
        new_challenges=new_challs,
        capital_delta_summary=capital_delta,
        innovation_assessment=innov_assess,
        updated_report=updated_report,
    )
