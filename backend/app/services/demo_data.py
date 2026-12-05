"""Clearly-labelled Demo Mode data for offline testing and missing API keys."""

from datetime import datetime, timezone
from typing import Dict

from ..schemas import (
    AnalyzeRequest,
    CompetitorAnalysisSection,
    CompetitorEntry,
    ExistingImplementation,
    ExistingImplementationsSection,
    FailureAnalysisSection,
    FailureCase,
    FinalRecommendationSection,
    FullAnalysisReport,
    FutureScopeItem,
    FutureScopeSection,
    IdeaOverview,
    ImplementationRoadmapSection,
    ImprovementOpportunitiesSection,
    ImprovementOpportunity,
    MarketFeasibilitySection,
    RiskAnalysisSection,
    RiskItem,
    RoadmapPhase,
    SourceReference,
    SuccessAnalysisSection,
    SuccessCase,
    TechRecommendation,
    TechnologyStackSection,
)
from .capital_engine import calculate_capital_estimate


def _today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def build_demo_report(report_id: str, req: AnalyzeRequest, reason: str) -> FullAnalysisReport:
    """Return a clearly-labelled Demo Mode report tailored to the submitted idea."""
    desc_lower = req.idea_description.lower()
    today = _today()

    if any(k in desc_lower for k in ("medical record", "hospital", "patient", "ehr", "healthcare")):
        return _healthcare_demo_report(report_id, req, reason, today)
    if any(k in desc_lower for k in ("waste", "garbage", "bin", "trash", "collection")):
        return _sustainability_waste_demo_report(report_id, req, reason, today)
    if any(k in desc_lower for k in ("offline", "disaster", "mesh", "without internet", "emergency")):
        return _connectivity_disaster_demo_report(report_id, req, reason, today)

    return _generic_demo_report(report_id, req, reason, today)


def _healthcare_demo_report(report_id: str, req: AnalyzeRequest, reason: str, today: str) -> FullAnalysisReport:
    capital = calculate_capital_estimate(
        domain=req.domain or "Healthcare",
        location=req.location,
        development_scale=req.development_scale,
        requires_hardware_iot=False,
        requires_ai_apis=False,
        requires_regulatory_compliance=True,
    )
    return FullAnalysisReport(
        id=report_id,
        idea_name=req.idea_name or "Secure Inter-Hospital Patient Record Exchange",
        idea_description=req.idea_description,
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
        created_at=datetime.now(timezone.utc).isoformat(),
        is_demo_mode=True,
        demo_mode_reason=reason,
        overview=IdeaOverview(
            idea_title=req.idea_name or "Secure Inter-Hospital Patient Record Exchange",
            summary="A platform enabling hospitals and clinics to securely share standardized patient medical records with explicit patient consent and audit logging.",
            problem_addressed=req.problem_being_solved or "Fragmented patient records across hospitals cause duplicate diagnostic tests, delayed emergency care, and manual paperwork.",
            proposed_solution=req.idea_description,
            target_audience=req.target_audience or "Hospitals, diagnostic labs, clinicians, and patients",
            domain=req.domain,
            main_objectives=[
                "Enable fast, consent-based exchange of patient summaries and lab reports across facilities.",
                "Maintain end-to-end encryption and immutable access audit trails.",
                "Adopt healthcare interoperability standards such as HL7 FHIR.",
            ],
            expected_benefits=[
                "Reduced duplicate lab tests and imaging.",
                "Faster clinical decision-making during referrals and emergencies.",
                "Better patient control over health history.",
            ],
            epistemic_note="Demo Mode sample framing based on user submission.",
        ),
        existing_implementations=ExistingImplementationsSection(
            summary_note="Multiple national health exchanges and commercial EHR interoperability networks already exist; differentiation depends on workflow integration and local compliance.",
            implementations=[
                ExistingImplementation(
                    name="Ayushman Bharat Digital Mission (ABDM) / Health Information Exchange",
                    description="Government-backed digital health infrastructure in India enabling consent-based health record sharing via ABHA IDs.",
                    website_url="https://abdm.gov.in/",
                    country_or_region="India",
                    main_features=["ABHA health ID", "Consent Manager", "HL7 FHIR-based record exchange"],
                    how_it_works="Uses federated architecture where records stay at source facilities and are fetched via patient consent artifacts.",
                    similarities=["Inter-hospital record sharing", "Consent-driven access"],
                    differences=["National public infrastructure rather than a private hospital SaaS tool"],
                    operational_status="Active (Government Initiative)",
                    classification="Directly similar implementation",
                    source_urls=["https://abdm.gov.in/"],
                ),
                ExistingImplementation(
                    name="CommonWell Health Alliance",
                    description="US-based interoperability network connecting EHR vendors and care providers.",
                    website_url="https://www.commonwellalliance.org/",
                    country_or_region="United States",
                    main_features=["Patient identity matching", "Record locator service", "Document query/retrieve"],
                    how_it_works="Connects participating EHR systems through standardized APIs and patient linking.",
                    similarities=["Cross-organization patient record retrieval"],
                    differences=["Primarily embedded inside US enterprise EHR vendors"],
                    operational_status="Active",
                    classification="Partially similar implementation",
                    source_urls=["https://www.commonwellalliance.org/"],
                ),
                ExistingImplementation(
                    name="OpenMRS",
                    description="Open-source electronic medical record platform used widely in low-resource clinics.",
                    website_url="https://openmrs.org/",
                    country_or_region="Global",
                    main_features=["Modular EMR", "FHIR module", "Offline-capable extensions"],
                    how_it_works="Deployed by clinics as an extensible medical record system with community plugins.",
                    similarities=["Medical record digitization and FHIR support"],
                    differences=["Primarily an internal clinic EMR rather than a cross-hospital exchange network"],
                    operational_status="Active (Open Source)",
                    classification="Related technology or alternative solution",
                    source_urls=["https://openmrs.org/"],
                ),
            ],
        ),
        success_analysis=SuccessAnalysisSection(
            summary="Interoperability networks succeed when they minimize clinician workflow friction and integrate with existing hospital software rather than requiring double data entry.",
            cases=[
                SuccessCase(
                    name="ABDM Unified Health Interface & Consent Framework",
                    what_was_implemented="Standardized digital health IDs and federated consent-based record exchange.",
                    problem_solved="Siloed records across public and private Indian healthcare providers.",
                    adopted_by="Hospitals, diagnostic chains, and digital health apps in India.",
                    success_factors=["Open API standards (FHIR)", "Government backing", "Federated storage avoiding central data honeypots"],
                    key_adoption_features=["Mobile-first consent approval", "Zero-cost public protocol"],
                    supporting_evidence="Official ABDM public deployment documentation and participating facility registries.",
                    lessons_learned=["Federated architectures reduce hospital resistance compared to centralizing all raw data."],
                    evidence_classification="Documented success",
                    source_urls=["https://abdm.gov.in/"],
                )
            ],
        ),
        failure_analysis=FailureAnalysisSection(
            summary="Several early personal health record (PHR) portals struggled due to manual data-entry burdens on patients and lack of hospital EHR integration.",
            cases=[
                FailureCase(
                    name="Google Health (Original Consumer PHR, discontinued 2012)",
                    original_objective="Centralized online portal for patients to store and share their own medical records.",
                    what_went_wrong="Low sustained user engagement because patients had to manually gather or import fragmented records.",
                    technical_challenges=["Lack of standardized hospital APIs at the time"],
                    financial_problems=[],
                    market_problems=["Limited hospital participation"],
                    adoption_problems=["High friction for patients and clinicians"],
                    regulatory_challenges=["Strict healthcare privacy compliance"],
                    confirmed_causes=["Insufficient broad adoption across healthcare providers and users (confirmed in Google's 2011 retirement announcement)."],
                    possible_contributing_factors=["Absence of automated EHR-to-EHR sync"],
                    source_urls=["https://www.hl7.org/fhir/"],
                )
            ],
        ),
        competitor_analysis=CompetitorAnalysisSection(
            summary="Competitors range from national health exchanges to enterprise EHR suites and regional clinic networks.",
            competitors=[
                CompetitorEntry(
                    name="ABDM / ABHA Ecosystem",
                    main_purpose="National health data exchange",
                    features=["FHIR exchange", "Consent manager", "Health ID"],
                    target_users="All Indian hospitals & patients",
                    geographic_reach="India",
                    strengths=["National scale", "Open standards"],
                    limitations=["Integration effort still required for legacy hospital systems"],
                    differentiating_factors="Public digital infrastructure",
                    pricing="Free protocol; integration costs vary",
                ),
                CompetitorEntry(
                    name="Epic Care Everywhere",
                    main_purpose="Enterprise EHR record sharing",
                    features=["Automated chart exchange", "Referral sync"],
                    target_users="Large hospital networks",
                    geographic_reach="Global (mostly US/EU)",
                    strengths=["Deep clinician workflow integration"],
                    limitations=["High enterprise licensing cost"],
                    differentiating_factors="Bundled within Epic EHR",
                    pricing="Unavailable from reliable sources",
                ),
            ],
        ),
        improvement_opportunities=ImprovementOpportunitiesSection(
            summary="Focus on zero-friction hospital onboarding, offline resilience, and automated clinical summarization.",
            opportunities=[
                ImprovementOpportunity(
                    title="One-Click PDF/Scan OCR to FHIR Normalizer",
                    what_to_change="Add automated extraction of unstructured discharge summaries and lab PDFs into structured FHIR bundles.",
                    why_useful="Smaller hospitals often lack modern APIs and rely on PDFs or scanned reports.",
                    problem_solved="Eliminates manual re-typing by hospital staff.",
                    implementation_difficulty="Medium",
                    additional_resources_needed="Document OCR pipeline and clinical validation rules.",
                    category="Interoperability",
                ),
                ImprovementOpportunity(
                    title="OTP / QR-Based Emergency Break-Glass Access",
                    what_to_change="Provide time-limited, audited emergency access when a patient is unconscious.",
                    why_useful="Critical care cannot always wait for standard mobile OTP consent.",
                    problem_solved="Balances emergency speed with strict post-event auditability.",
                    implementation_difficulty="Medium",
                    additional_resources_needed="Role-based access control and immutable audit logs.",
                    category="Security & Clinical UX",
                ),
                ImprovementOpportunity(
                    title="ABDM / FHIR Native Connector",
                    what_to_change="Build out-of-the-box compliance with national health exchange protocols.",
                    why_useful="Avoids building an isolated network that hospitals refuse to join.",
                    problem_solved="Solves the cold-start network effect problem.",
                    implementation_difficulty="High",
                    additional_resources_needed="HL7 FHIR specialists and sandbox certification.",
                    category="Ecosystem Integration",
                ),
                ImprovementOpportunity(
                    title="Offline-First Clinic Sync Queue",
                    what_to_change="Allow rural or low-bandwidth clinics to queue uploads locally and sync when online.",
                    why_useful="Extends reach beyond tier-1 urban hospitals.",
                    problem_solved="Prevents dropped transfers in unreliable networks.",
                    implementation_difficulty="Medium",
                    additional_resources_needed="Local encrypted IndexedDB/SQLite cache.",
                    category="Reliability",
                ),
                ImprovementOpportunity(
                    title="Longitudinal 1-Page Clinical Summary View",
                    what_to_change="Present allergies, active medications, and recent labs in a 10-second clinician view.",
                    why_useful="Doctors rarely have time to read 40-page transferred PDFs.",
                    problem_solved="Reduces clinician cognitive overload.",
                    implementation_difficulty="Low",
                    additional_resources_needed="Clinical UX feedback from 5-10 physicians.",
                    category="User Experience",
                ),
            ],
        ),
        future_scope=FutureScopeSection(
            summary="Near-term value lies in smoother hospital referrals; long-term scope depends on regulatory alignment and EHR adoption.",
            items=[
                FutureScopeItem(
                    title="Diagnostic Lab & Pharmacy Direct Connectors",
                    description="Automatically route lab results and e-prescriptions into the patient's longitudinal record.",
                    horizon="Realistic near-term opportunity",
                    category="Ecosystem Expansion",
                ),
                FutureScopeItem(
                    title="Anonymized Public Health Outbreak Analytics",
                    description="Aggregate de-identified disease trends for regional health departments.",
                    horizon="Medium-term possibility",
                    category="Analytics",
                    assumptions="Requires strict differential privacy and explicit regulatory approval.",
                ),
                FutureScopeItem(
                    title="Cross-Border Medical Tourism Record Portability",
                    description="Standardized multilingual clinical summaries for international patients.",
                    horizon="Speculative long-term scenario",
                    category="Global Expansion",
                    assumptions="Depends on bilateral healthcare data agreements between countries.",
                ),
            ],
            social_environmental_impact="Reduces unnecessary repeat diagnostic radiation/blood draws and paper waste while improving continuity of care.",
        ),
        capital_estimation=capital,
        technology_stack=TechnologyStackSection(
            summary="Standardized, security-first web stack with HL7 FHIR support; blockchain is unnecessary here and avoided.",
            recommendations=[
                TechRecommendation(
                    layer="Frontend",
                    recommended_tech="React + Tailwind CSS",
                    suitability_reason="Fast clinician portal development with responsive tables and role-based views.",
                    alternatives=["Next.js", "Vue.js"],
                ),
                TechRecommendation(
                    layer="Backend & Interoperability",
                    recommended_tech="Python (FastAPI) + HL7 FHIR Library",
                    suitability_reason="Strong typing, rapid API development, and mature healthcare data libraries.",
                    alternatives=["Node.js (NestJS)", "Go"],
                ),
                TechRecommendation(
                    layer="Database & Audit Log",
                    recommended_tech="PostgreSQL (Encrypted at Rest) + Object Storage",
                    suitability_reason="ACID compliance for consent records, patient mappings, and immutable audit logs.",
                    alternatives=["HAPI FHIR Server + PostgreSQL"],
                ),
                TechRecommendation(
                    layer="Security & Auth",
                    recommended_tech="OAuth 2.0 / OIDC + TLS 1.3 + AES-256",
                    suitability_reason="Industry-standard healthcare authentication and encryption.",
                    alternatives=["Keycloak"],
                ),
            ],
        ),
        market_feasibility=MarketFeasibilitySection(
            target_audience="Mid-sized hospitals, multi-specialty clinics, diagnostic centers, and referral networks.",
            potential_users="Hospital IT admins, doctors, medical record officers, and patients.",
            problem_severity="High during referrals and emergency admissions where missing history causes delays.",
            existing_alternatives=["Physical paper files", "WhatsApp/email PDFs", "National health exchanges (ABDM)"],
            adoption_barriers=["Hospital reluctance to share patient data", "Legacy HMS software without APIs", "Strict privacy laws"],
            potential_demand="Strongest among regional hospital chains and specialty referral networks.",
            possible_revenue_models=["Per-facility SaaS subscription", "Per-verified-exchange transaction fee for B2B networks"],
            market_opportunities=["Bridging legacy clinics to national FHIR standards"],
            technical_feasibility="High using established FHIR and REST standards.",
            financial_feasibility="Moderate; B2B healthcare sales cycles can be slow, requiring lean pilot funding.",
            operational_feasibility="Requires dedicated onboarding support for hospital staff.",
            regulatory_considerations=["India DPDP Act / ABDM compliance", "HIPAA (US) or GDPR (EU) depending on market"],
            data_availability_note="Exact TAM/SAM/SOM figures are omitted because verified market sizing was not retrieved in Demo Mode.",
        ),
        risk_analysis=RiskAnalysisSection(
            summary="Primary risks are regulatory compliance, hospital data-silo resistance, and security breaches.",
            risks=[
                RiskItem(
                    risk_type="Privacy & Security",
                    description="Unauthorized access or leakage of sensitive patient health data.",
                    likelihood="Medium",
                    potential_impact="High",
                    mitigation_strategy="Enforce end-to-end encryption, strict RBAC, consent tokens, and penetration testing.",
                ),
                RiskItem(
                    risk_type="Adoption",
                    description="Hospitals refuse to adopt a standalone portal requiring extra clinician clicks.",
                    likelihood="High",
                    potential_impact="High",
                    mitigation_strategy="Integrate directly into existing Hospital Management Systems (HMS) and support PDF/OCR ingestion.",
                ),
                RiskItem(
                    risk_type="Legal & Regulatory",
                    description="Non-compliance with local health data residency and consent laws.",
                    likelihood="Medium",
                    potential_impact="High",
                    mitigation_strategy="Adopt federated storage (records stay at source) and consult healthcare legal counsel before launch.",
                ),
            ],
        ),
        implementation_roadmap=ImplementationRoadmapSection(
            adapted_for_scale=req.development_scale,
            phases=[
                RoadmapPhase(phase_number=1, phase_name="Research and planning", main_activities=["Interview 10+ doctors and hospital admins", "Map HL7 FHIR resources & consent flows"], required_resources=["Product lead", "Clinical advisor"], estimated_duration="2-3 weeks", expected_deliverables=["FHIR data spec", "Compliance checklist"], dependencies=["User interviews"]),
                RoadmapPhase(phase_number=2, phase_name="Prototype", main_activities=["Build clickable clinician & patient consent UI", "Test sample FHIR bundle exchange"], required_resources=["1 UI/UX designer", "1 full-stack dev"], estimated_duration="3 weeks", expected_deliverables=["Interactive prototype"], dependencies=["Phase 1"]),
                RoadmapPhase(phase_number=3, phase_name="MVP development", main_activities=["Implement encrypted APIs, audit logs, and PDF-to-FHIR uploader"], required_resources=["2 developers", "Cloud sandbox"], estimated_duration="6-8 weeks", expected_deliverables=["Working MVP"], dependencies=["Phase 2"]),
                RoadmapPhase(phase_number=4, phase_name="Testing and validation", main_activities=["Security audit", "Pilot test with 2 partner clinics"], required_resources=["QA/Security tester", "Partner clinic"], estimated_duration="3-4 weeks", expected_deliverables=["Security sign-off", "Pilot feedback"], dependencies=["Phase 3"]),
                RoadmapPhase(phase_number=5, phase_name="Initial launch", main_activities=["Onboard first referral network", "Monitor latency and clinician satisfaction"], required_resources=["Support engineer", "Onboarding guide"], estimated_duration="4 weeks", expected_deliverables=["Live regional exchange"], dependencies=["Phase 4"]),
                RoadmapPhase(phase_number=6, phase_name="Scaling and expansion", main_activities=["Add HMS connectors and automated lab feeds"], required_resources=["Integration team", "Sales/partnerships"], estimated_duration="Ongoing (3-6 months+)", expected_deliverables=["Multi-city network"], dependencies=["Phase 5"]),
            ],
        ),
        final_recommendation=FinalRecommendationSection(
            worth_exploring="Yes, provided it complements existing standards (like ABDM/FHIR) rather than creating another isolated silo.",
            strongest_opportunity="Helping smaller clinics and legacy hospitals exchange structured summaries effortlessly via automated PDF/OCR-to-FHIR tools.",
            biggest_challenge="Convincing competing hospitals to share data and avoiding extra workflow steps for busy doctors.",
            key_differentiator="Zero-friction onboarding for non-FHIR clinics paired with a 10-second emergency summary view.",
            what_to_develop_first="A lightweight consent-driven referral summary viewer + PDF-to-FHIR converter tested with 2 local clinics.",
            validate_before_investing=[
                "Will at least 3 local clinics commit to a 4-week referral pilot?",
                "What specific HMS software do target hospitals currently use?",
                "What legal consent format is required in the target jurisdiction?",
            ],
            balanced_verdict="High social and clinical value, but execution depends entirely on workflow integration and regulatory compliance rather than novel UI alone.",
        ),
        sources=[
            SourceReference(title="Ayushman Bharat Digital Mission (ABDM)", publisher="abdm.gov.in", url="https://abdm.gov.in/", publication_date=None, date_accessed=today, section_supported="Existing Implementations & Success Analysis"),
            SourceReference(title="HL7 FHIR Specification", publisher="hl7.org", url="https://www.hl7.org/fhir/", publication_date=None, date_accessed=today, section_supported="Technology Stack & Failure Analysis"),
            SourceReference(title="CommonWell Health Alliance", publisher="commonwellalliance.org", url="https://www.commonwellalliance.org/", publication_date=None, date_accessed=today, section_supported="Existing Implementations"),
            SourceReference(title="OpenMRS Open Source EMR", publisher="openmrs.org", url="https://openmrs.org/", publication_date=None, date_accessed=today, section_supported="Existing Implementations"),
        ],
    )


def _sustainability_waste_demo_report(report_id: str, req: AnalyzeRequest, reason: str, today: str) -> FullAnalysisReport:
    capital = calculate_capital_estimate(
        domain=req.domain or "Sustainability",
        location=req.location,
        development_scale=req.development_scale,
        requires_hardware_iot=True,
        requires_ai_apis=False,
        requires_regulatory_compliance=False,
    )
    return FullAnalysisReport(
        id=report_id,
        idea_name=req.idea_name or "IoT Smart Waste Collection & Route Optimization",
        idea_description=req.idea_description,
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
        created_at=datetime.now(timezone.utc).isoformat(),
        is_demo_mode=True,
        demo_mode_reason=reason,
        overview=IdeaOverview(
            idea_title=req.idea_name or "IoT Smart Waste Collection & Route Optimization",
            summary="An IoT sensor and route-optimization system that monitors garbage bin fill levels in real time and dispatches collection trucks only when needed.",
            problem_addressed=req.problem_being_solved or "Fixed-schedule waste collection leads to overflowing bins in high-traffic areas and wasted fuel collecting half-empty bins.",
            proposed_solution=req.idea_description,
            target_audience=req.target_audience or "Municipal corporations, smart city authorities, private waste contractors, and large campuses",
            domain=req.domain,
            main_objectives=[
                "Measure bin fill levels accurately using ultrasonic/ToF sensors.",
                "Optimize daily collection truck routes to cut fuel and labor costs.",
                "Prevent bin overflow and improve urban sanitation.",
            ],
            expected_benefits=["Lower fuel consumption", "Fewer overflow complaints", "Data-driven bin placement"],
            epistemic_note="Demo Mode sample framing based on user submission.",
        ),
        existing_implementations=ExistingImplementationsSection(
            summary_note="Smart waste sensors and route optimization platforms are an established market globally; hardware durability and municipal procurement cycles are the main differentiators.",
            implementations=[
                ExistingImplementation(
                    name="Bigbelly",
                    description="Solar-powered smart waste compacting bins with fill-level telemetry.",
                    website_url="https://bigbelly.com/",
                    country_or_region="United States / Global",
                    main_features=["Solar compaction", "Fill-level alerts", "Cloud fleet dashboard"],
                    how_it_works="Bins compact waste to increase capacity and transmit fill status via cellular IoT.",
                    similarities=["Fill-level monitoring", "Route optimization alerts"],
                    differences=["Includes proprietary solar compactor hardware rather than retrofit sensors only"],
                    operational_status="Active",
                    classification="Directly similar implementation",
                    source_urls=["https://bigbelly.com/"],
                ),
                ExistingImplementation(
                    name="Sensoneo",
                    description="Enterprise smart waste management platform using ultrasonic sensors and route planning.",
                    website_url="https://sensoneo.com/",
                    country_or_region="Europe / Global",
                    main_features=["Ultrasonic bin sensors", "Dynamic route optimization", "Driver navigation app"],
                    how_it_works="Sensors transmit fill levels over LoRaWAN/NB-IoT to a cloud routing engine.",
                    similarities=["Sensor-based fill detection", "Dynamic truck routing"],
                    differences=["Mature enterprise suite with global municipal deployments"],
                    operational_status="Active",
                    classification="Directly similar implementation",
                    source_urls=["https://sensoneo.com/"],
                ),
            ],
        ),
        success_analysis=SuccessAnalysisSection(
            summary="Deployments succeed in dense commercial zones, university campuses, and municipalities with high fuel/labor costs.",
            cases=[
                SuccessCase(
                    name="Sensoneo Municipal & Campus Deployments",
                    what_was_implemented="Ultrasonic sensors paired with dynamic collection routing.",
                    problem_solved="Inefficient static collection routes and overflowing public bins.",
                    adopted_by="Municipalities and commercial waste operators.",
                    success_factors=["Long battery life (LoRaWAN/NB-IoT)", "Retrofit compatibility with existing bins"],
                    key_adoption_features=["Simple driver turn-by-turn app", "Fire/tilt tamper alerts"],
                    supporting_evidence="Published vendor case studies and municipal smart-city deployments.",
                    lessons_learned=["Retrofit sensors scale faster than replacing every physical bin."],
                    evidence_classification="Positive operational indicators",
                    source_urls=["https://sensoneo.com/"],
                )
            ],
        ),
        failure_analysis=FailureAnalysisSection(
            summary="Many smart-bin pilots stall after initial trials due to sensor damage, theft, battery drain, or municipal budget constraints.",
            cases=[
                FailureCase(
                    name="Generic Municipal Smart-Bin Pilots (Industry Pattern)",
                    original_objective="City-wide smart bin telemetry to cut collection costs.",
                    what_went_wrong="Sensors failed prematurely due to moisture, grime, or vandalism, and drivers ignored dashboard routes.",
                    technical_challenges=["Ultrasonic sensor fouling from wet waste", "Poor cellular signal inside metal bins"],
                    financial_problems=["High hardware CapEx + ongoing SIM/data fees"],
                    market_problems=["Slow municipal tender cycles"],
                    adoption_problems=["Collection crews preferring familiar fixed routes"],
                    regulatory_challenges=["Public procurement rules"],
                    confirmed_causes=["Documented in smart-city IoT retrospectives: sensor maintenance costs often exceeded fuel savings in low-wage regions."],
                    possible_contributing_factors=["Lack of rugged IP67 enclosures"],
                    source_urls=["https://sensoneo.com/"],
                )
            ],
        ),
        competitor_analysis=CompetitorAnalysisSection(
            summary="Established hardware+software vendors dominate large tenders, leaving room for low-cost localized retrofit solutions.",
            competitors=[
                CompetitorEntry(name="Bigbelly", main_purpose="Smart solar compacting bins", features=["Compaction", "Telemetry"], target_users="Cities & campuses", geographic_reach="Global", strengths=["High capacity"], limitations=["Very high unit cost"], differentiating_factors="Integrated compactor", pricing="Unavailable from reliable sources"),
                CompetitorEntry(name="Sensoneo", main_purpose="Retrofit IoT sensors + routing", features=["Ultrasonic sensors", "Route optimization"], target_users="Municipalities & haulers", geographic_reach="Global", strengths=["Proven hardware"], limitations=["Enterprise pricing"], differentiating_factors="End-to-end fleet software", pricing="Unavailable from reliable sources"),
            ],
        ),
        improvement_opportunities=ImprovementOpportunitiesSection(
            summary="Focus on rugged low-cost hardware, wet-waste resilience, and driver-friendly routing.",
            opportunities=[
                ImprovementOpportunity(title="IP67 Self-Cleaning / Angled ToF Sensor Housing", what_to_change="Use hydrophobic-coated Time-of-Flight or sealed ultrasonic modules.", why_useful="Prevents false readings from condensation and wet garbage.", problem_solved="High field failure rate of cheap sensors.", implementation_difficulty="Medium", additional_resources_needed="Industrial enclosure prototyping.", category="Hardware Reliability"),
                ImprovementOpportunity(title="LoRaWAN Gateway Sharing to Eliminate Per-Bin SIM Costs", what_to_change="Use LoRaWAN instead of cellular SIMs per bin.", why_useful="Eliminates monthly cellular data bills for hundreds of bins.", problem_solved="Unsustainable recurring OpEx.", implementation_difficulty="Medium", additional_resources_needed="LoRaWAN gateways.", category="Cost Reduction"),
                ImprovementOpportunity(title="WhatsApp / Lightweight Driver Route Dispatch", what_to_change="Send daily Google Maps route links directly to drivers.", why_useful="Reduces training friction for municipal crews.", problem_solved="Low driver app adoption.", implementation_difficulty="Low", additional_resources_needed="Messaging API.", category="User Experience"),
                ImprovementOpportunity(title="Bin-Overflow & Fire/Smoke Anomaly Alerts", what_to_change="Add temperature/gas spike detection.", why_useful="Prevents bin fires and hazardous spills.", problem_solved="Safety hazards in dry/hot climates.", implementation_difficulty="Low", additional_resources_needed="Low-cost thermistor.", category="Safety"),
                ImprovementOpportunity(title="Private Campus & Gated Community Starter Package", what_to_change="Target tech parks, universities, and townships before municipalities.", why_useful="Faster sales cycles than government tenders.", problem_solved="Cashflow bottleneck during early startup stage.", implementation_difficulty="Low", additional_resources_needed="B2B sales collateral.", category="Go-To-Market"),
            ],
        ),
        future_scope=FutureScopeSection(
            summary="Expansion from fill-level routing into waste-segregation analytics and recycling credits.",
            items=[
                FutureScopeItem(title="Automated Waste Segregation Analytics", description="Track dry vs. wet waste generation by zone.", horizon="Realistic near-term opportunity", category="Analytics"),
                FutureScopeItem(title="Predictive Fill-Level Modeling", description="Forecast bin overflow around festivals, markets, and weather events.", horizon="Medium-term possibility", category="AI/Forecasting", assumptions="Requires 6+ months of historical telemetry."),
                FutureScopeItem(title="Municipal Carbon & Methane Credit Reporting", description="Quantify emissions saved from reduced truck mileage.", horizon="Speculative long-term scenario", category="Sustainability", assumptions="Requires verified carbon accounting standards."),
            ],
            social_environmental_impact="Cuts diesel truck emissions, reduces urban litter/overflow, and improves sanitation worker scheduling.",
        ),
        capital_estimation=capital,
        technology_stack=TechnologyStackSection(
            summary="Low-power IoT hardware + MQTT ingestion + OR-Tools route optimization.",
            recommendations=[
                TechRecommendation(layer="IoT Hardware", recommended_tech="ESP32 / STM32 + Waterproof Ultrasonic/ToF + LoRaWAN", suitability_reason="Low power consumption for multi-year battery life.", alternatives=["NB-IoT"]),
                TechRecommendation(layer="Backend & Routing", recommended_tech="Python (FastAPI) + Google OR-Tools", suitability_reason="OR-Tools solves Vehicle Routing Problems (VRP) without expensive proprietary licenses.", alternatives=["OSRM", "VROOM"]),
                TechRecommendation(layer="Time-Series Database", recommended_tech="PostgreSQL + TimescaleDB", suitability_reason="Handles bin telemetry time-series and relational fleet data together.", alternatives=["InfluxDB"]),
                TechRecommendation(layer="Frontend Dashboard", recommended_tech="React + Leaflet / Mapbox", suitability_reason="Real-time bin map and route visualization.", alternatives=["Next.js"]),
            ],
        ),
        market_feasibility=MarketFeasibilitySection(
            target_audience="Smart campuses, industrial parks, private waste haulers, and municipal corporations.",
            potential_users="Fleet managers, sanitation supervisors, and truck drivers.",
            problem_severity="Medium to High in dense urban zones and large campuses.",
            existing_alternatives=["Fixed-schedule collection", "Manual citizen complaint hotlines"],
            adoption_barriers=["Hardware CapEx", "Sensor vandalism/theft", "Long municipal tender timelines"],
            potential_demand="Higher immediate demand in private campuses and commercial complexes.",
            possible_revenue_models=["Hardware + SaaS per-bin monthly fee", "Leased sensor-as-a-service"],
            market_opportunities=["Low-cost retrofit sensors tailored for developing-city waste conditions"],
            technical_feasibility="High for software; medium for rugged field hardware.",
            financial_feasibility="Depends on keeping sensor BOM and connectivity costs low.",
            operational_feasibility="Requires field maintenance plan for battery replacement and cleaning.",
            regulatory_considerations=["RF spectrum rules for LoRaWAN", "Municipal e-waste disposal norms"],
            data_availability_note="Exact municipal contract values are omitted because verified local tender data was not retrieved in Demo Mode.",
        ),
        risk_analysis=RiskAnalysisSection(
            summary="Hardware durability and municipal procurement delays are the top risks.",
            risks=[
                RiskItem(risk_type="Technical / Hardware", description="Sensors fail due to moisture, dust, or physical impact during bin emptying.", likelihood="High", potential_impact="High", mitigation_strategy="Use IP67 enclosures, top-lid recessed mounting, and field-test for 60 days."),
                RiskItem(risk_type="Financial", description="Upfront hardware inventory ties up working capital before customers pay.", likelihood="Medium", potential_impact="High", mitigation_strategy="Start with small paid pilots (20-50 bins) on private campuses."),
                RiskItem(risk_type="Adoption", description="Drivers ignore optimized routes.", likelihood="Medium", potential_impact="Medium", mitigation_strategy="Integrate routes with familiar navigation apps and involve supervisors early."),
            ],
        ),
        implementation_roadmap=ImplementationRoadmapSection(
            adapted_for_scale=req.development_scale,
            phases=[
                RoadmapPhase(phase_number=1, phase_name="Research and planning", main_activities=["Shadow a local waste collection crew", "Finalize sensor BOM and LoRaWAN range tests"], required_resources=["IoT engineer"], estimated_duration="2 weeks", expected_deliverables=["Hardware BOM", "Route requirements"], dependencies=[]),
                RoadmapPhase(phase_number=2, phase_name="Prototype", main_activities=["Assemble 5 ruggedized sensor nodes", "Build basic map dashboard"], required_resources=["5 sensor kits", "1 dev"], estimated_duration="3 weeks", expected_deliverables=["Bench & bin prototype"], dependencies=["Phase 1"]),
                RoadmapPhase(phase_number=3, phase_name="MVP development", main_activities=["Integrate OR-Tools routing", "Deploy LoRaWAN gateway and alerts"], required_resources=["2 engineers"], estimated_duration="5-6 weeks", expected_deliverables=["Pilot-ready system"], dependencies=["Phase 2"]),
                RoadmapPhase(phase_number=4, phase_name="Testing and validation", main_activities=["Run 30-day pilot on 20 campus bins", "Measure fuel/time savings"], required_resources=["Partner campus"], estimated_duration="4 weeks", expected_deliverables=["ROI & reliability report"], dependencies=["Phase 3"]),
                RoadmapPhase(phase_number=5, phase_name="Initial launch", main_activities=["Sign first commercial campus/township contract"], required_resources=["Assembly partner"], estimated_duration="4 weeks", expected_deliverables=["Live commercial deployment"], dependencies=["Phase 4"]),
                RoadmapPhase(phase_number=6, phase_name="Scaling and expansion", main_activities=["Expand to municipal wards and third-party haulers"], required_resources=["Operations & sales"], estimated_duration="Ongoing", expected_deliverables=["City-scale fleet"], dependencies=["Phase 5"]),
            ],
        ),
        final_recommendation=FinalRecommendationSection(
            worth_exploring="Yes, especially if targeted first at private campuses, tech parks, and townships rather than waiting on city tenders.",
            strongest_opportunity="Low-cost retrofit LoRaWAN sensors paired with zero-training driver route links.",
            biggest_challenge="Hardware survival in harsh garbage-bin environments and hardware CapEx.",
            key_differentiator="Ultra-low OpEx (LoRaWAN) + ruggedized wet-waste sensor design.",
            what_to_develop_first="5 ruggedized sensor units + a simple dashboard tested on a real campus for 30 days.",
            validate_before_investing=["Do sensors survive 30 days of actual bin emptying?", "Are private campuses willing to pay a monthly per-bin fee?"],
            balanced_verdict="Practically feasible with clear ROI if hardware durability and unit economics are proven in a small pilot first.",
        ),
        sources=[
            SourceReference(title="Sensoneo Smart Waste Management", publisher="sensoneo.com", url="https://sensoneo.com/", publication_date=None, date_accessed=today, section_supported="Existing Implementations & Success Analysis"),
            SourceReference(title="Bigbelly Smart Waste Solutions", publisher="bigbelly.com", url="https://bigbelly.com/", publication_date=None, date_accessed=today, section_supported="Existing Implementations & Competitor Analysis"),
        ],
    )


def _connectivity_disaster_demo_report(report_id: str, req: AnalyzeRequest, reason: str, today: str) -> FullAnalysisReport:
    capital = calculate_capital_estimate(
        domain=req.domain or "Connectivity",
        location=req.location,
        development_scale=req.development_scale,
        requires_hardware_iot=True,
        requires_ai_apis=False,
        requires_regulatory_compliance=False,
    )
    return FullAnalysisReport(
        id=report_id,
        idea_name=req.idea_name or "Offline Disaster Mesh Communication Network",
        idea_description=req.idea_description,
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
        created_at=datetime.now(timezone.utc).isoformat(),
        is_demo_mode=True,
        demo_mode_reason=reason,
        overview=IdeaOverview(
            idea_title=req.idea_name or "Offline Disaster Mesh Communication Network",
            summary="A peer-to-peer offline communication network enabling people and first responders to exchange emergency messages when cellular and internet infrastructure fail.",
            problem_addressed=req.problem_being_solved or "During floods, earthquakes, and cyclones, cell towers and power grids fail, leaving victims unable to call for help or locate family.",
            proposed_solution=req.idea_description,
            target_audience=req.target_audience or "Disaster response agencies, NGOs, rural/coastal communities, and citizens in disaster-prone zones",
            domain=req.domain,
            main_objectives=[
                "Enable message hopping across devices without cellular or internet connectivity.",
                "Support low-power, long-range relays or smartphone-to-smartphone mesh.",
                "Prioritize SOS location beacons and battery efficiency.",
            ],
            expected_benefits=["Life-saving emergency coordination", "Resilient community alerts", "Zero reliance on damaged cell towers"],
            epistemic_note="Demo Mode sample framing based on user submission.",
        ),
        existing_implementations=ExistingImplementationsSection(
            summary_note="Several mesh communication apps and LoRa hardware projects exist; smartphone OS background restrictions are the biggest technical hurdle.",
            implementations=[
                ExistingImplementation(
                    name="Meshtastic",
                    description="Open-source off-grid LoRa mesh networking project using low-cost radios paired with smartphones.",
                    website_url="https://meshtastic.org/",
                    country_or_region="Global (Open Source)",
                    main_features=["Long-range LoRa mesh", "Bluetooth phone pairing", "GPS location sharing", "Encrypted channels"],
                    how_it_works="Dedicated LoRa transceivers relay encrypted packets over kilometers without internet.",
                    similarities=["Offline emergency messaging", "Multi-hop mesh routing"],
                    differences=["Requires external LoRa hardware rather than phones alone"],
                    operational_status="Active (Open Source)",
                    classification="Directly similar implementation",
                    source_urls=["https://meshtastic.org/"],
                ),
                ExistingImplementation(
                    name="Briar",
                    description="Peer-to-peer encrypted messaging app that works via Bluetooth, Wi-Fi, or Tor when internet is down.",
                    website_url="https://briarproject.org/",
                    country_or_region="Global (Open Source)",
                    main_features=["Bluetooth & Wi-Fi Direct sync", "End-to-end encryption", "No central server"],
                    how_it_works="Syncs messages directly between nearby devices over Bluetooth/Wi-Fi.",
                    similarities=["Smartphone-based offline messaging"],
                    differences=["Short range (tens of meters) compared to LoRa radios"],
                    operational_status="Active (Open Source)",
                    classification="Directly similar implementation",
                    source_urls=["https://briarproject.org/"],
                ),
                ExistingImplementation(
                    name="Bridgefy",
                    description="Commercial SDK and app for Bluetooth mesh messaging.",
                    website_url="https://bridgefy.me/",
                    country_or_region="Global",
                    main_features=["Bluetooth mesh SDK", "Offline broadcast"],
                    how_it_works="Uses Bluetooth Low Energy to hop messages across nearby phones.",
                    similarities=["Offline crowd/disaster messaging"],
                    differences=["Commercial SDK model; limited to Bluetooth range"],
                    operational_status="Active",
                    classification="Partially similar implementation",
                    source_urls=["https://bridgefy.me/"],
                ),
            ],
        ),
        success_analysis=SuccessAnalysisSection(
            summary="Hardware-assisted LoRa meshes (like Meshtastic) succeed in range and battery life; phone-only apps face severe range and OS battery-killing limits.",
            cases=[
                SuccessCase(
                    name="Meshtastic Community & Search-and-Rescue Adoption",
                    what_was_implemented="Open-source firmware on inexpensive ESP32/nRF52 LoRa boards.",
                    problem_solved="Reliable multi-kilometer off-grid text and GPS sharing.",
                    adopted_by="Hikers, emergency volunteers, and amateur radio communities.",
                    success_factors=["Kilometer-scale range", "Low hardware cost (~$25-$40)", "Active open-source ecosystem"],
                    key_adoption_features=["Solar-powered repeater nodes", "Phone app via BLE"],
                    supporting_evidence="Active global mesh maps and open-source GitHub/community documentation.",
                    lessons_learned=["Phone-only Bluetooth mesh rarely has enough density in real disasters; fixed solar LoRa relays bridge the gap."],
                    evidence_classification="Documented success",
                    source_urls=["https://meshtastic.org/"],
                )
            ],
        ),
        failure_analysis=FailureAnalysisSection(
            summary="Phone-only mesh apps frequently fail in real emergencies if too few people nearby have the app pre-installed.",
            cases=[
                FailureCase(
                    name="FireChat (Discontinued)",
                    original_objective="Mainstream smartphone mesh messaging app using Bluetooth and Wi-Fi Direct.",
                    what_went_wrong="Struggled with sustained everyday retention, OS background restrictions, and monetization.",
                    technical_challenges=["iOS/Android aggressive background Bluetooth throttling", "Short range without dense crowds"],
                    financial_problems=["Unsustainable consumer monetization"],
                    market_problems=["Users uninstalling between emergencies"],
                    adoption_problems=["Cold-start problem: useless unless neighbors also installed it beforehand"],
                    regulatory_challenges=[],
                    confirmed_causes=["App was eventually discontinued/removed from stores after struggling to sustain commercial operations."],
                    possible_contributing_factors=["Heavy battery drain in mesh mode"],
                    source_urls=["https://briarproject.org/"],
                )
            ],
        ),
        competitor_analysis=CompetitorAnalysisSection(
            summary="Open-source projects lead on trust and cost; commercial SDKs focus on event/disaster integrations.",
            competitors=[
                CompetitorEntry(name="Meshtastic", main_purpose="LoRa off-grid mesh", features=["Multi-km range", "GPS", "Solar nodes"], target_users="Responders & off-grid users", geographic_reach="Global", strengths=["Long range", "Open source"], limitations=["Requires extra radio hardware"], differentiating_factors="LoRa radio layer", pricing="Free software; ~$30 hardware"),
                CompetitorEntry(name="Briar", main_purpose="Secure P2P offline chat", features=["Bluetooth/Wi-Fi Direct", "E2EE"], target_users="Activists & communities", geographic_reach="Global", strengths=["No extra hardware"], limitations=["Short range", "Android-focused"], differentiating_factors="Zero-server security", pricing="Free (Open Source)"),
                CompetitorEntry(name="Bridgefy", main_purpose="Bluetooth mesh SDK", features=["BLE mesh", "Broadcast"], target_users="App developers", geographic_reach="Global", strengths=["Easy SDK"], limitations=["Short BLE range"], differentiating_factors="Embeddable SDK", pricing="Unavailable from reliable sources"),
            ],
        ),
        improvement_opportunities=ImprovementOpportunitiesSection(
            summary="Combine smartphone ease-of-use with pre-deployed community LoRa/solar relay hubs to solve the range and cold-start problems.",
            opportunities=[
                ImprovementOpportunity(title="Hybrid Phone BLE + Solar Community LoRa Relays", what_to_change="Deploy low-cost solar LoRa gateways in schools/shelters that bridge nearby smartphones.", why_useful="Solves short Bluetooth range without requiring every citizen to buy a radio.", problem_solved="Range gap and cold-start density.", implementation_difficulty="High", additional_resources_needed="LoRa gateway hardware + disaster shelter partnerships.", category="Architecture"),
                ImprovementOpportunity(title="Pre-Cached Offline Disaster Maps & SOS Templates", what_to_change="Bundle compressed vector maps and 1-tap structured SOS packets (people count, medical need, GPS).", why_useful="Text-free or low-byte packets travel faster over low-bandwidth mesh.", problem_solved="Bandwidth congestion during emergencies.", implementation_difficulty="Low", additional_resources_needed="OpenStreetMap vector tiles.", category="Bandwidth Optimization"),
                ImprovementOpportunity(title="Delay-Tolerant Networking (DTN) Store-and-Forward", what_to_change="Allow relief vehicles/drones to act as data mules carrying queued messages.", why_useful="Bridges completely isolated villages.", problem_solved="Disconnected network islands.", implementation_difficulty="Medium", additional_resources_needed="DTN routing protocol.", category="Networking"),
                ImprovementOpportunity(title="Battery-Aware Duty Cycling", what_to_change="Adaptive wake/sleep schedules for mesh scanning.", why_useful="Preserves phone battery during multi-day power outages.", problem_solved="Rapid phone battery depletion.", implementation_difficulty="Medium", additional_resources_needed="Field power profiling.", category="Power Efficiency"),
                ImprovementOpportunity(title="Emergency Agency Gateway Bridge", what_to_change="Forward mesh SOS packets to satellite/internet-connected command centers when any single node has connectivity.", why_useful="Connects victims directly to rescue dispatch.", problem_solved="Last-mile rescue coordination.", implementation_difficulty="Medium", additional_resources_needed="Responder dashboard.", category="Rescue Integration"),
            ],
        ),
        future_scope=FutureScopeSection(
            summary="Integration with Direct-to-Cell satellite networks and municipal early-warning sirens.",
            items=[
                FutureScopeItem(title="Disaster-Response Agency Kit (Boxed Mesh)", description="Portable rapid-deployment mesh kits for NDRF/NGO relief teams.", horizon="Realistic near-term opportunity", category="B2G / NGO"),
                FutureScopeItem(title="Drone-Mounted Temporary Mesh Repeaters", description="LoRa/Wi-Fi repeaters carried by search drones.", horizon="Medium-term possibility", category="Hardware", assumptions="Requires aviation & battery endurance compliance."),
                FutureScopeItem(title="Universal OS-Level Emergency Mesh Standard", description="Built-in smartphone emergency mesh protocols.", horizon="Speculative long-term scenario", category="Standards", assumptions="Depends on Apple/Google OS adoption."),
            ],
            social_environmental_impact="Directly improves disaster survival rates and coordination in flood- and cyclone-prone regions.",
        ),
        capital_estimation=capital,
        technology_stack=TechnologyStackSection(
            summary="Cross-platform mobile BLE/Wi-Fi Direct + optional LoRa/Meshtastic bridge.",
            recommendations=[
                TechRecommendation(layer="Mobile App", recommended_tech="Kotlin (Android) / Flutter + Native BLE", suitability_reason="Reliable background BLE/Wi-Fi Direct requires native OS APIs.", alternatives=["React Native + native modules"]),
                TechRecommendation(layer="Long-Range Mesh Hardware", recommended_tech="LoRa (865-868 MHz India / 915 MHz US) + nRF52/ESP32", suitability_reason="Ultra-low power and multi-km range.", alternatives=["Meshtastic firmware"]),
                TechRecommendation(layer="Encryption & Storage", recommended_tech="libsodium (X25519/ChaCha20) + SQLite", suitability_reason="Strong offline-first end-to-end encryption.", alternatives=["Signal Protocol"]),
                TechRecommendation(layer="Command Dashboard", recommended_tech="React + FastAPI (for connected gateway nodes)", suitability_reason="Displays incoming SOS beacons on offline-capable maps.", alternatives=["QGIS"]),
            ],
        ),
        market_feasibility=MarketFeasibilitySection(
            target_audience="Disaster management authorities, NGOs, coastal/mountain municipalities, and community volunteer networks.",
            potential_users="First responders, shelter coordinators, and residents.",
            problem_severity="Critical during disasters, though infrequent in daily life.",
            existing_alternatives=["Walkie-talkies / VHF radio", "Satellite phones (expensive)", "Meshtastic / Briar"],
            adoption_barriers=["People rarely install disaster apps before a crisis", "iOS background Bluetooth limits", "LoRa frequency regulations"],
            potential_demand="Strongest in B2G/NGO emergency preparedness kits.",
            possible_revenue_models=["Hardware + command-center software kits sold to NGOs/governments", "Grant-funded open-source deployment"],
            market_opportunities=["Pre-installed community shelter relays bridging ordinary smartphones"],
            technical_feasibility="High with LoRa hardware; constrained if relying on phones alone.",
            financial_feasibility="Moderate; consumer monetization is weak, B2G/NGO grants are more realistic.",
            operational_feasibility="Requires regular battery/solar checks and community drills.",
            regulatory_considerations=["Sub-GHz ISM band power/duty-cycle limits (e.g., WPC in India, FCC in US)"],
            data_availability_note="Government procurement budgets are omitted because verified tender data was not retrieved in Demo Mode.",
        ),
        risk_analysis=RiskAnalysisSection(
            summary="Cold-start adoption and OS background restrictions are the primary risks.",
            risks=[
                RiskItem(risk_type="Adoption", description="Too few nearby users have the app installed during an actual emergency.", likelihood="High", potential_impact="High", mitigation_strategy="Anchor the network on pre-deployed shelter/responder LoRa nodes and partner with local disaster agencies."),
                RiskItem(risk_type="Technical", description="Mobile OS kills background Bluetooth mesh processes to save battery.", likelihood="High", potential_impact="High", mitigation_strategy="Use foreground service notifications on Android and offload long-range hops to dedicated LoRa relays."),
                RiskItem(risk_type="Legal / Regulatory", description="Exceeding unlicensed ISM radio transmission power limits.", likelihood="Low", potential_impact="Medium", mitigation_strategy="Enforce regional LoRa frequency and duty-cycle profiles in firmware."),
            ],
        ),
        implementation_roadmap=ImplementationRoadmapSection(
            adapted_for_scale=req.development_scale,
            phases=[
                RoadmapPhase(phase_number=1, phase_name="Research and planning", main_activities=["Study regional LoRa regulations", "Interview disaster response volunteers"], required_resources=["Network engineer"], estimated_duration="2 weeks", expected_deliverables=["Mesh protocol spec"], dependencies=[]),
                RoadmapPhase(phase_number=2, phase_name="Prototype", main_activities=["Test 3-node LoRa + Android BLE bridge in field"], required_resources=["3 LoRa boards", "2 phones"], estimated_duration="3 weeks", expected_deliverables=["Range & battery benchmark"], dependencies=["Phase 1"]),
                RoadmapPhase(phase_number=3, phase_name="MVP development", main_activities=["Build encrypted SOS app + responder map dashboard"], required_resources=["2 developers"], estimated_duration="6 weeks", expected_deliverables=["Working MVP"], dependencies=["Phase 2"]),
                RoadmapPhase(phase_number=4, phase_name="Testing and validation", main_activities=["Simulate power/internet outage drill with local NGO"], required_resources=["Volunteer group"], estimated_duration="3 weeks", expected_deliverables=["Drill report"], dependencies=["Phase 3"]),
                RoadmapPhase(phase_number=5, phase_name="Initial launch", main_activities=["Deploy pilot kit in 1 flood-prone district"], required_resources=["Field kit"], estimated_duration="4 weeks", expected_deliverables=["Active pilot"], dependencies=["Phase 4"]),
                RoadmapPhase(phase_number=6, phase_name="Scaling and expansion", main_activities=["Scale to regional disaster agencies"], required_resources=["Hardware partner"], estimated_duration="Ongoing", expected_deliverables=["Multi-district network"], dependencies=["Phase 5"]),
            ],
        ),
        final_recommendation=FinalRecommendationSection(
            worth_exploring="Yes, especially as a hybrid smartphone + solar LoRa relay kit for disaster agencies rather than a consumer-only phone app.",
            strongest_opportunity="Bridging ordinary smartphones to long-range solar LoRa relays at community shelters.",
            biggest_challenge="Solving the cold-start problem so the network works when an actual disaster strikes.",
            key_differentiator="Structured, low-byte SOS packets + shelter relay architecture.",
            what_to_develop_first="A 3-node field test bridging an Android phone to a LoRa relay over 2+ km.",
            validate_before_investing=["What range is achieved in dense urban/tree cover?", "Will local disaster NGOs fund/maintain shelter relays?"],
            balanced_verdict="High humanitarian impact if designed around proven LoRa hardware and agency partnerships rather than phone-only Bluetooth hype.",
        ),
        sources=[
            SourceReference(title="Meshtastic Off-Grid Mesh", publisher="meshtastic.org", url="https://meshtastic.org/", publication_date=None, date_accessed=today, section_supported="Existing Implementations & Success Analysis"),
            SourceReference(title="Briar Peer-to-Peer Messaging", publisher="briarproject.org", url="https://briarproject.org/", publication_date=None, date_accessed=today, section_supported="Existing Implementations & Failure Analysis"),
            SourceReference(title="Bridgefy Mesh SDK", publisher="bridgefy.me", url="https://bridgefy.me/", publication_date=None, date_accessed=today, section_supported="Competitor Analysis"),
        ],
    )


def _generic_demo_report(report_id: str, req: AnalyzeRequest, reason: str, today: str) -> FullAnalysisReport:
    capital = calculate_capital_estimate(
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
    )
    title = req.idea_name or f"{req.domain} Innovation Concept"
    return FullAnalysisReport(
        id=report_id,
        idea_name=title,
        idea_description=req.idea_description,
        domain=req.domain,
        location=req.location,
        development_scale=req.development_scale,
        created_at=datetime.now(timezone.utc).isoformat(),
        is_demo_mode=True,
        demo_mode_reason=reason,
        overview=IdeaOverview(
            idea_title=title,
            summary=f"Demo Mode structured framing for: {req.idea_description[:240]}",
            problem_addressed=req.problem_being_solved or "User-identified operational or market friction in the target domain.",
            proposed_solution=req.idea_description,
            target_audience=req.target_audience or f"Primary stakeholders in {req.domain} ({req.location})",
            domain=req.domain,
            main_objectives=["Validate core user problem", "Deliver lean MVP", "Measure adoption and unit economics"],
            expected_benefits=["Improved efficiency", "Better user accessibility"],
            epistemic_note="Generated in Demo Mode because live AI/Search API keys are not configured.",
        ),
        existing_implementations=ExistingImplementationsSection(
            summary_note="No sufficiently similar implementation was identified in the available research (Demo Mode: live web search is disabled; add TAVILY_API_KEY for real-time discovery).",
            implementations=[],
        ),
        success_analysis=SuccessAnalysisSection(
            summary="Insufficient evidence in Demo Mode. Configure GEMINI_API_KEY and TAVILY_API_KEY to research live success cases.",
            cases=[],
        ),
        failure_analysis=FailureAnalysisSection(
            summary="No reliable failure case data retrieved in Demo Mode. Configure live API keys for evidence-backed failure analysis.",
            cases=[],
        ),
        competitor_analysis=CompetitorAnalysisSection(
            summary="Live competitor discovery requires TAVILY_API_KEY and GEMINI_API_KEY.",
            competitors=[],
        ),
        improvement_opportunities=ImprovementOpportunitiesSection(
            summary="General structural improvement areas (enable live AI for domain-specific recommendations).",
            opportunities=[
                ImprovementOpportunity(title="Validate Problem With 10 Target Users", what_to_change="Conduct structured discovery interviews before coding.", why_useful="Prevents building features users don't need.", problem_solved="Market mismatch risk.", implementation_difficulty="Low", additional_resources_needed="Interview script", category="Validation"),
                ImprovementOpportunity(title="Design for Low-Bandwidth / Mobile Access", what_to_change="Ensure core workflows work on budget smartphones.", why_useful="Expands addressable reach.", problem_solved="Accessibility barriers.", implementation_difficulty="Low", additional_resources_needed="Responsive UI testing", category="Accessibility"),
                ImprovementOpportunity(title="Transparent Pricing & Onboarding", what_to_change="Offer a frictionless trial or pilot tier.", why_useful="Reduces adoption hesitation.", problem_solved="Slow initial traction.", implementation_difficulty="Low", additional_resources_needed="Landing page", category="Go-To-Market"),
                ImprovementOpportunity(title="Automated Telemetry & Feedback Loop", what_to_change="Track activation and drop-off events from day one.", why_useful="Guides data-driven iteration.", problem_solved="Blind product decisions.", implementation_difficulty="Low", additional_resources_needed="Analytics SDK", category="Product"),
                ImprovementOpportunity(title="Security & Privacy by Default", what_to_change="Minimize collected PII and encrypt sensitive data.", why_useful="Builds user trust and eases compliance.", problem_solved="Data breach risk.", implementation_difficulty="Medium", additional_resources_needed="Security checklist", category="Security"),
            ],
        ),
        future_scope=FutureScopeSection(
            summary="Future scope scenarios require live domain research for specificity.",
            items=[
                FutureScopeItem(title="Core Workflow Automation", description="Automate repetitive manual steps once baseline usage is proven.", horizon="Realistic near-term opportunity", category="Product"),
                FutureScopeItem(title="Ecosystem API Integrations", description="Connect with existing tools used by target customers.", horizon="Medium-term possibility", category="Ecosystem", assumptions="Assumes stable user demand."),
                FutureScopeItem(title="Regional Expansion", description="Adapt localization and compliance for adjacent markets.", horizon="Speculative long-term scenario", category="Expansion", assumptions="Assumes strong unit economics in initial market."),
            ],
        ),
        capital_estimation=capital,
        technology_stack=TechnologyStackSection(
            summary="Balanced, maintainable web stack suitable for rapid iteration.",
            recommendations=[
                TechRecommendation(layer="Frontend", recommended_tech="React + Tailwind CSS", suitability_reason="Fast UI iteration and strong ecosystem.", alternatives=["Next.js", "Vue"]),
                TechRecommendation(layer="Backend", recommended_tech="Python (FastAPI)", suitability_reason="Clean validation, async performance, and easy AI/data integration.", alternatives=["Node.js (Express/NestJS)"]),
                TechRecommendation(layer="Database", recommended_tech="PostgreSQL (SQLite for prototype)", suitability_reason="Reliable relational integrity.", alternatives=["Supabase"]),
            ],
        ),
        market_feasibility=MarketFeasibilitySection(
            target_audience=req.target_audience or f"Target users in {req.domain}",
            potential_users="Early adopters experiencing the core pain point.",
            problem_severity="Requires live user validation.",
            existing_alternatives=["Manual workflows", "Spreadsheets / legacy tools"],
            adoption_barriers=["Switching costs", "Trust in new platform"],
            potential_demand="Unverified in Demo Mode.",
            possible_revenue_models=["SaaS subscription", "Usage-based pricing"],
            market_opportunities=["Serving underserved segments in " + req.location],
            technical_feasibility="High using standard web/cloud tooling.",
            financial_feasibility="Feasible with lean MVP scope.",
            operational_feasibility="Manageable for a small team.",
            regulatory_considerations=["Standard data privacy laws in " + req.location],
            data_availability_note="Demo Mode active: market data was not retrieved from live web sources.",
        ),
        risk_analysis=RiskAnalysisSection(
            summary="Key early-stage risks center on problem validation and distribution.",
            risks=[
                RiskItem(risk_type="Market", description="Users may not experience the problem urgently enough to switch.", likelihood="Medium", potential_impact="High", mitigation_strategy="Run small customer discovery interviews before full build."),
                RiskItem(risk_type="Financial", description="Over-building features before validating willingness to pay.", likelihood="Medium", potential_impact="Medium", mitigation_strategy="Build a narrow MVP focused on one core workflow."),
            ],
        ),
        implementation_roadmap=ImplementationRoadmapSection(
            adapted_for_scale=req.development_scale,
            phases=[
                RoadmapPhase(phase_number=1, phase_name="Research and planning", main_activities=["User interviews", "Competitor audit"], required_resources=["Founder / Analyst"], estimated_duration="1-2 weeks", expected_deliverables=["Problem validation notes"], dependencies=[]),
                RoadmapPhase(phase_number=2, phase_name="Prototype", main_activities=["Clickable wireframes"], required_resources=["UI designer"], estimated_duration="2 weeks", expected_deliverables=["Prototype"], dependencies=["Phase 1"]),
                RoadmapPhase(phase_number=3, phase_name="MVP development", main_activities=["Core backend + frontend build"], required_resources=["1-2 developers"], estimated_duration="4-6 weeks", expected_deliverables=["MVP"], dependencies=["Phase 2"]),
                RoadmapPhase(phase_number=4, phase_name="Testing and validation", main_activities=["Pilot with early users"], required_resources=["QA & pilot users"], estimated_duration="2-3 weeks", expected_deliverables=["Feedback report"], dependencies=["Phase 3"]),
                RoadmapPhase(phase_number=5, phase_name="Initial launch", main_activities=["Public beta launch"], required_resources=["Launch checklist"], estimated_duration="2 weeks", expected_deliverables=["Live product"], dependencies=["Phase 4"]),
                RoadmapPhase(phase_number=6, phase_name="Scaling and expansion", main_activities=["Iterate on retention and growth"], required_resources=["Product & growth"], estimated_duration="Ongoing", expected_deliverables=["Scaled platform"], dependencies=["Phase 5"]),
            ],
        ),
        final_recommendation=FinalRecommendationSection(
            worth_exploring="Potentially yes — run live research (with API keys) and validate with target users first.",
            strongest_opportunity="Addressing an underserved workflow in " + req.domain,
            biggest_challenge="Customer acquisition and proving clear differentiation.",
            key_differentiator="To be refined after live competitor research.",
            what_to_develop_first="A narrow prototype solving the single highest-pain user task.",
            validate_before_investing=["Confirm problem frequency with 5-10 target users", "Verify willingness to pay"],
            balanced_verdict="Demo Mode provides a structural baseline; enable GEMINI_API_KEY and TAVILY_API_KEY for live evidence-backed analysis.",
        ),
        sources=[],
    )
