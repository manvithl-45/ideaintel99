"""Programmatic capital estimation engine in Python."""

from typing import Dict, List, Tuple

from ..schemas import CapitalEstimationSection, CapitalPhaseEstimate, CostLineItem

# Currency metadata & purchasing-power-adjusted baseline multipliers relative to USD
_CURRENCY_CONFIG: Dict[str, Tuple[str, str, float]] = {
    "india": ("INR", "₹", 28.0),  # Local Indian engineering/cloud/ops cost factor vs USD
    "global": ("USD", "$", 1.0),
    "united states": ("USD", "$", 1.0),
    "usa": ("USD", "$", 1.0),
    "uk": ("GBP", "£", 0.80),
    "united kingdom": ("GBP", "£", 0.80),
    "europe": ("EUR", "€", 0.92),
    "eu": ("EUR", "€", 0.92),
}

_SCALE_MULTIPLIERS: Dict[str, float] = {
    "college project / prototype": 0.15,
    "minimum viable product (mvp)": 1.0,
    "startup / commercial product": 2.4,
    "large-scale enterprise solution": 5.5,
}


def _resolve_currency(location: str) -> Tuple[str, str, float]:
    loc = (location or "Global").strip().lower()
    for key, cfg in _CURRENCY_CONFIG.items():
        if key in loc:
            return cfg
    return ("USD", "$", 1.0)


def _resolve_scale_factor(scale: str) -> float:
    s = (scale or "Minimum Viable Product (MVP)").strip().lower()
    for key, factor in _SCALE_MULTIPLIERS.items():
        if key in s or s in key:
            return factor
    if "prototype" in s or "college" in s:
        return 0.15
    if "enterprise" in s:
        return 5.5
    if "startup" in s or "commercial" in s:
        return 2.4
    return 1.0


def _round_nice(val: float, currency: str) -> float:
    if currency == "INR":
        return float(round(val / 500.0) * 500) if val >= 5000 else float(round(val / 100.0) * 100)
    return float(round(val / 50.0) * 50) if val >= 500 else float(round(val / 10.0) * 10)


def calculate_capital_estimate(
    domain: str,
    location: str,
    development_scale: str,
    team_size: int | None = None,
    requires_hardware_iot: bool = False,
    requires_ai_apis: bool = True,
    requires_regulatory_compliance: bool = False,
) -> CapitalEstimationSection:
    """
    Programmatically compute Prototype, MVP, Launch, Scaling, and Monthly Operational costs
    based on geographic market, scale, and technical requirements.
    """
    currency, symbol, curr_mult = _resolve_currency(location)
    scale_mult = _resolve_scale_factor(development_scale)
    team_mult = max(1.0, (team_size or 2) / 2.0)

    # Base USD line items for an MVP
    base_items = [
        ("UI/UX Design & Prototyping", "Wireframes, user flows, responsive design system", 600, 1400, 3000),
        ("Frontend Development", "Web/mobile interface, state management, responsive views", 1500, 3200, 6500),
        ("Backend & Database Engineering", "API server, authentication, database schema, integrations", 1800, 3800, 7500),
        ("Testing & QA", "Automated tests, usability testing, security checks", 400, 1000, 2200),
        ("Cloud Hosting & Domain (Initial)", "Domain registration, SSL, staging & production hosting", 150, 400, 1200),
        ("Go-To-Market & Pilot Launch", "Initial user onboarding, documentation, pilot outreach", 500, 1500, 4000),
    ]

    if requires_ai_apis:
        base_items.append(
            ("AI / Search API Credits", "LLM inference, embeddings, and web search API usage", 150, 500, 1800)
        )
    if requires_hardware_iot or any(k in domain.lower() for k in ("iot", "connectivity", "sustainability", "agriculture", "smart")):
        base_items.append(
            ("Hardware / IoT Sensors & Field Units", "Microcontrollers, sensors, enclosures, connectivity modules", 600, 1800, 5000)
        )
    if requires_regulatory_compliance or any(k in domain.lower() for k in ("health", "finance", "fintech", "medical")):
        base_items.append(
            ("Compliance, Security & Legal Review", "Data privacy audit, domain compliance, terms & policies", 500, 1500, 4500)
        )

    cost_breakdown: List[CostLineItem] = []
    for cat, desc, min_u, exp_u, high_u in base_items:
        factor = curr_mult * scale_mult * (team_mult if "Development" in cat or "Engineering" in cat else 1.0)
        cost_breakdown.append(
            CostLineItem(
                category=cat,
                description=desc,
                minimum=_round_nice(min_u * factor, currency),
                expected=_round_nice(exp_u * factor, currency),
                higher_budget=_round_nice(high_u * factor, currency),
                basis="Estimated / Assumed",
            )
        )

    # Programmatic totals
    mvp_min = sum(item.minimum for item in cost_breakdown)
    mvp_exp = sum(item.expected for item in cost_breakdown)
    mvp_high = sum(item.higher_budget for item in cost_breakdown)

    proto_min = _round_nice(mvp_min * 0.25, currency)
    proto_exp = _round_nice(mvp_exp * 0.28, currency)
    proto_high = _round_nice(mvp_high * 0.30, currency)

    launch_min = _round_nice(mvp_min * 0.35, currency)
    launch_exp = _round_nice(mvp_exp * 0.40, currency)
    launch_high = _round_nice(mvp_high * 0.45, currency)

    scale_min = _round_nice(mvp_min * 1.40, currency)
    scale_exp = _round_nice(mvp_exp * 1.80, currency)
    scale_high = _round_nice(mvp_high * 2.30, currency)

    monthly_min = _round_nice((120 + (100 if requires_ai_apis else 0)) * curr_mult * max(0.5, scale_mult * 0.6), currency)
    monthly_exp = _round_nice((320 + (250 if requires_ai_apis else 0)) * curr_mult * max(0.6, scale_mult * 0.7), currency)
    monthly_high = _round_nice((850 + (600 if requires_ai_apis else 0)) * curr_mult * max(0.8, scale_mult * 0.9), currency)

    phase_estimates = [
        CapitalPhaseEstimate(
            phase_name="1. Prototype Development",
            minimum=proto_min,
            expected=proto_exp,
            higher_budget=proto_high,
            notes="Core proof-of-concept, basic UI, and feasibility validation.",
        ),
        CapitalPhaseEstimate(
            phase_name="2. MVP Development",
            minimum=mvp_min,
            expected=mvp_exp,
            higher_budget=mvp_high,
            notes="Production-ready core features, database, auth, and testing.",
        ),
        CapitalPhaseEstimate(
            phase_name="3. Initial Launch",
            minimum=launch_min,
            expected=launch_exp,
            higher_budget=launch_high,
            notes="Pilot deployment, user onboarding, feedback loops, and initial marketing.",
        ),
        CapitalPhaseEstimate(
            phase_name="4. Scaling & Expansion",
            minimum=scale_min,
            expected=scale_exp,
            higher_budget=scale_high,
            notes="Multi-region infrastructure, team expansion, and enterprise hardening.",
        ),
    ]

    monthly_ops = CapitalPhaseEstimate(
        phase_name="Monthly Operational Cost (OpEx)",
        minimum=monthly_min,
        expected=monthly_exp,
        higher_budget=monthly_high,
        notes="Recurring cloud hosting, AI/API usage, monitoring, and routine maintenance.",
    )

    total_init_min = _round_nice(mvp_min + launch_min, currency)
    total_init_exp = _round_nice(mvp_exp + launch_exp, currency)
    total_init_high = _round_nice(mvp_high + launch_high, currency)

    assumptions = [
        f"Currency calibrated for {location} ({currency}) with local engineering & infrastructure cost factors.",
        f"Scope calibrated for '{development_scale}' (scale multiplier: {scale_mult}x).",
        "Initial capital combines MVP development and initial launch; ongoing OpEx is reported separately.",
        "Assumes small agile team using open-source frameworks and managed cloud services.",
    ]

    excluded = [
        "Full-time executive salaries or office real-estate leases",
        "Large-scale paid advertising or mass media campaigns",
        "Custom hardware manufacturing tooling / factory molds",
        "Patent filing fees and multi-jurisdiction litigation insurance",
    ]

    return CapitalEstimationSection(
        currency=currency,
        currency_symbol=symbol,
        location=location,
        development_scale=development_scale,
        phase_estimates=phase_estimates,
        monthly_operational_cost=monthly_ops,
        cost_breakdown=cost_breakdown,
        total_initial_capital_minimum=total_init_min,
        total_initial_capital_expected=total_init_exp,
        total_initial_capital_higher=total_init_high,
        assumptions=assumptions,
        confidence_level="Medium",
        excluded_costs=excluded,
    )
