"""Pydantic schemas for IDEAINTEL API requests and structured analysis responses."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field


# ============================================================================
# Request Schemas
# ============================================================================


class AnalyzeRequest(BaseModel):
    idea_name: Optional[str] = Field(default=None, max_length=200)
    idea_description: str = Field(..., min_length=10, max_length=5000)
    problem_being_solved: Optional[str] = Field(default=None, max_length=2000)
    target_audience: Optional[str] = Field(default=None, max_length=500)
    domain: str = Field(default="Other", max_length=100)
    location: str = Field(default="Global", max_length=100)
    development_scale: str = Field(default="Minimum Viable Product (MVP)", max_length=100)


class EstimateCostRequest(BaseModel):
    idea_description: str = Field(..., min_length=10, max_length=5000)
    domain: str = Field(default="Software and SaaS", max_length=100)
    location: str = Field(default="India", max_length=100)
    development_scale: str = Field(default="Minimum Viable Product (MVP)", max_length=100)
    team_size: Optional[int] = Field(default=None, ge=1, le=100)
    requires_hardware_iot: bool = False
    requires_ai_apis: bool = True
    requires_regulatory_compliance: bool = False


class EvolveRequest(BaseModel):
    original_analysis_id: Optional[str] = None
    original_idea_description: str = Field(..., min_length=10, max_length=5000)
    modified_idea_description: str = Field(..., min_length=10, max_length=5000)
    idea_name: Optional[str] = Field(default=None, max_length=200)
    domain: str = Field(default="Other", max_length=100)
    location: str = Field(default="Global", max_length=100)
    development_scale: str = Field(default="Minimum Viable Product (MVP)", max_length=100)


# ============================================================================
# Module A: Idea Overview
# ============================================================================


class IdeaOverview(BaseModel):
    idea_title: str
    summary: str
    problem_addressed: str
    proposed_solution: str
    target_audience: str
    domain: str
    main_objectives: List[str] = Field(default_factory=list)
    expected_benefits: List[str] = Field(default_factory=list)
    epistemic_note: str = "Structured from user submission."


# ============================================================================
# Module B: Existing Implementations
# ============================================================================


class ExistingImplementation(BaseModel):
    name: str
    description: str
    website_url: Optional[str] = None
    country_or_region: Optional[str] = "Unknown"
    main_features: List[str] = Field(default_factory=list)
    how_it_works: str
    similarities: List[str] = Field(default_factory=list)
    differences: List[str] = Field(default_factory=list)
    operational_status: str = "Unknown / Unverified"
    classification: Literal[
        "Directly similar implementation",
        "Partially similar implementation",
        "Related technology or alternative solution",
        "Research or experimental prototype",
    ]
    source_urls: List[str] = Field(default_factory=list)


class ExistingImplementationsSection(BaseModel):
    summary_note: str
    implementations: List[ExistingImplementation] = Field(default_factory=list)


# ============================================================================
# Module C: Success Analysis
# ============================================================================


class SuccessCase(BaseModel):
    name: str
    what_was_implemented: str
    problem_solved: str
    adopted_by: str
    success_factors: List[str] = Field(default_factory=list)
    key_adoption_features: List[str] = Field(default_factory=list)
    supporting_evidence: str
    lessons_learned: List[str] = Field(default_factory=list)
    evidence_classification: Literal[
        "Documented success",
        "Positive operational indicators",
        "Reported but independently unverified success",
        "Insufficient evidence",
    ]
    source_urls: List[str] = Field(default_factory=list)


class SuccessAnalysisSection(BaseModel):
    summary: str
    cases: List[SuccessCase] = Field(default_factory=list)


# ============================================================================
# Module D: Failure Analysis
# ============================================================================


class FailureCase(BaseModel):
    name: str
    original_objective: str
    what_went_wrong: str
    technical_challenges: List[str] = Field(default_factory=list)
    financial_problems: List[str] = Field(default_factory=list)
    market_problems: List[str] = Field(default_factory=list)
    adoption_problems: List[str] = Field(default_factory=list)
    regulatory_challenges: List[str] = Field(default_factory=list)
    confirmed_causes: List[str] = Field(default_factory=list)
    possible_contributing_factors: List[str] = Field(default_factory=list)
    source_urls: List[str] = Field(default_factory=list)


class FailureAnalysisSection(BaseModel):
    summary: str
    cases: List[FailureCase] = Field(default_factory=list)


# ============================================================================
# Module E: Competitor Analysis
# ============================================================================


class CompetitorEntry(BaseModel):
    name: str
    main_purpose: str
    features: List[str] = Field(default_factory=list)
    target_users: str
    geographic_reach: str
    strengths: List[str] = Field(default_factory=list)
    limitations: List[str] = Field(default_factory=list)
    differentiating_factors: str
    pricing: str = "Unavailable from reliable sources"


class CompetitorAnalysisSection(BaseModel):
    summary: str
    competitors: List[CompetitorEntry] = Field(default_factory=list)


# ============================================================================
# Module F: Improvement Opportunities
# ============================================================================


class ImprovementOpportunity(BaseModel):
    title: str
    what_to_change: str
    why_useful: str
    problem_solved: str
    implementation_difficulty: Literal["Low", "Medium", "High"]
    additional_resources_needed: str
    category: str = "Product & UX"


class ImprovementOpportunitiesSection(BaseModel):
    summary: str
    opportunities: List[ImprovementOpportunity] = Field(default_factory=list)


# ============================================================================
# Module G: Future Scope
# ============================================================================


class FutureScopeItem(BaseModel):
    title: str
    description: str
    horizon: Literal[
        "Realistic near-term opportunity",
        "Medium-term possibility",
        "Speculative long-term scenario",
    ]
    category: str
    assumptions: Optional[str] = None


class FutureScopeSection(BaseModel):
    summary: str
    items: List[FutureScopeItem] = Field(default_factory=list)
    social_environmental_impact: Optional[str] = None


# ============================================================================
# Module H: Capital Estimation
# ============================================================================


class CostLineItem(BaseModel):
    category: str
    description: str
    minimum: float
    expected: float
    higher_budget: float
    basis: Literal["Researched benchmark", "Estimated / Assumed"] = "Estimated / Assumed"


class CapitalPhaseEstimate(BaseModel):
    phase_name: str
    minimum: float
    expected: float
    higher_budget: float
    notes: str


class CapitalEstimationSection(BaseModel):
    currency: str
    currency_symbol: str
    location: str
    development_scale: str
    phase_estimates: List[CapitalPhaseEstimate] = Field(default_factory=list)
    monthly_operational_cost: CapitalPhaseEstimate
    cost_breakdown: List[CostLineItem] = Field(default_factory=list)
    total_initial_capital_minimum: float
    total_initial_capital_expected: float
    total_initial_capital_higher: float
    assumptions: List[str] = Field(default_factory=list)
    confidence_level: Literal["Low", "Medium", "High"] = "Medium"
    excluded_costs: List[str] = Field(default_factory=list)
    disclaimer: str = (
        "All financial figures are approximate planning estimates, not guaranteed quotations."
    )


# ============================================================================
# Module I: Technology Stack
# ============================================================================


class TechRecommendation(BaseModel):
    layer: str
    recommended_tech: str
    suitability_reason: str
    alternatives: List[str] = Field(default_factory=list)


class TechnologyStackSection(BaseModel):
    summary: str
    recommendations: List[TechRecommendation] = Field(default_factory=list)


# ============================================================================
# Module J: Market and Feasibility
# ============================================================================


class MarketFeasibilitySection(BaseModel):
    target_audience: str
    potential_users: str
    problem_severity: str
    existing_alternatives: List[str] = Field(default_factory=list)
    adoption_barriers: List[str] = Field(default_factory=list)
    potential_demand: str
    possible_revenue_models: List[str] = Field(default_factory=list)
    market_opportunities: List[str] = Field(default_factory=list)
    technical_feasibility: str
    financial_feasibility: str
    operational_feasibility: str
    regulatory_considerations: List[str] = Field(default_factory=list)
    data_availability_note: str


# ============================================================================
# Module K: Risk Analysis
# ============================================================================


class RiskItem(BaseModel):
    risk_type: str
    description: str
    likelihood: Literal["Low", "Medium", "High"]
    potential_impact: Literal["Low", "Medium", "High"]
    mitigation_strategy: str


class RiskAnalysisSection(BaseModel):
    summary: str
    risks: List[RiskItem] = Field(default_factory=list)


# ============================================================================
# Module L: Implementation Roadmap
# ============================================================================


class RoadmapPhase(BaseModel):
    phase_number: int
    phase_name: str
    main_activities: List[str] = Field(default_factory=list)
    required_resources: List[str] = Field(default_factory=list)
    estimated_duration: str
    expected_deliverables: List[str] = Field(default_factory=list)
    dependencies: List[str] = Field(default_factory=list)


class ImplementationRoadmapSection(BaseModel):
    adapted_for_scale: str
    phases: List[RoadmapPhase] = Field(default_factory=list)


# ============================================================================
# Module M: Final Recommendation
# ============================================================================


class FinalRecommendationSection(BaseModel):
    worth_exploring: str
    strongest_opportunity: str
    biggest_challenge: str
    key_differentiator: str
    what_to_develop_first: str
    validate_before_investing: List[str] = Field(default_factory=list)
    balanced_verdict: str


# ============================================================================
# Module N: Sources and References
# ============================================================================


class SourceReference(BaseModel):
    title: str
    publisher: str
    url: str
    publication_date: Optional[str] = None
    date_accessed: str
    section_supported: str


# ============================================================================
# Complete Report & Evolution & Job Status
# ============================================================================


class FullAnalysisReport(BaseModel):
    id: str
    idea_name: Optional[str] = None
    idea_description: str
    domain: str
    location: str
    development_scale: str
    created_at: str
    is_demo_mode: bool = False
    demo_mode_reason: Optional[str] = None
    disclaimer: str = (
        "This report is for informational and research purposes only and does not constitute "
        "professional financial, legal, medical, or investment advice."
    )

    overview: IdeaOverview
    existing_implementations: ExistingImplementationsSection
    success_analysis: SuccessAnalysisSection
    failure_analysis: FailureAnalysisSection
    competitor_analysis: CompetitorAnalysisSection
    improvement_opportunities: ImprovementOpportunitiesSection
    future_scope: FutureScopeSection
    capital_estimation: CapitalEstimationSection
    technology_stack: TechnologyStackSection
    market_feasibility: MarketFeasibilitySection
    risk_analysis: RiskAnalysisSection
    implementation_roadmap: ImplementationRoadmapSection
    final_recommendation: FinalRecommendationSection
    sources: List[SourceReference] = Field(default_factory=list)


class EvolutionComparison(BaseModel):
    original_idea: str
    modified_idea: str
    key_changes_identified: List[str] = Field(default_factory=list)
    new_opportunities: List[str] = Field(default_factory=list)
    new_challenges: List[str] = Field(default_factory=list)
    capital_delta_summary: str
    innovation_assessment: str
    updated_report: FullAnalysisReport


class AnalysisHistorySummary(BaseModel):
    id: str
    idea_name: Optional[str] = None
    idea_description: str
    domain: str
    location: str
    development_scale: str
    is_demo_mode: bool
    created_at: str


class AnalysisStageStatus(BaseModel):
    stage_number: int
    stage_name: str
    status: Literal["pending", "in_progress", "completed", "failed"]


class AnalysisJobStatus(BaseModel):
    job_id: str
    status: Literal["running", "completed", "failed"]
    current_stage: int
    stages: List[AnalysisStageStatus]
    analysis_id: Optional[str] = None
    error: Optional[str] = None
