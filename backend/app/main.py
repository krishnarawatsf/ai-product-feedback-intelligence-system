from __future__ import annotations

from contextlib import asynccontextmanager
from datetime import datetime, timezone
from itertools import count

from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .models import (
    AIAnalysis,
    DashboardPayload,
    FeedbackImportRequest,
    FeedbackItem,
    PriorityScore,
    ThemeSummary,
    WeeklyReport,
)
from .scoring import analyze_feedback, build_priority_score, summarize_themes

app = FastAPI(title="AI Product Feedback Intelligence System", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_feedback_id = count(1)

SEED_FEEDBACK = [
    FeedbackImportRequest(
        source="support",
        customer="Northstar Health",
        segment="enterprise",
        product_area="billing",
        text="The billing export is broken and our finance team is blocked every month.",
    ),
    FeedbackImportRequest(
        source="feature_request",
        customer="Orbit Retail",
        segment="mid-market",
        product_area="search",
        text="We need better search filters so analysts can find customer records faster.",
    ),
    FeedbackImportRequest(
        source="survey",
        customer="Acme Labs",
        segment="enterprise",
        product_area="onboarding",
        text="Onboarding is confusing and setup takes too long for new admins.",
    ),
    FeedbackImportRequest(
        source="app_review",
        customer="Indie Builder",
        segment="self-serve",
        product_area="performance",
        text="The app feels slow when loading dashboards, but I love the collaboration workflow.",
    ),
    FeedbackImportRequest(
        source="interview",
        customer="Vertex Systems",
        segment="enterprise",
        product_area="integrations",
        text="We want a Slack integration and better webhook support for automation.",
    ),
]

feedback_store: list[FeedbackItem] = []
analysis_store: dict[int, AIAnalysis] = {}


def seed_data() -> None:
    if feedback_store:
        return
    for record in SEED_FEEDBACK:
        import_feedback(record)


@asynccontextmanager
async def lifespan(_: FastAPI):
    seed_data()
    yield


app.router.lifespan_context = lifespan

def import_feedback(payload: FeedbackImportRequest) -> FeedbackItem:
    item = FeedbackItem(
        id=next(_feedback_id),
        source=payload.source,
        customer=payload.customer,
        segment=payload.segment,
        product_area=payload.product_area,
        text=payload.text,
        created_at=datetime.now(timezone.utc),
    )
    feedback_store.append(item)
    analysis_store[item.id] = analyze_feedback(item)
    return item


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/feedback", response_model=list[FeedbackItem])
def list_feedback() -> list[FeedbackItem]:
    return list(reversed(feedback_store))


@app.post("/feedback/import", response_model=FeedbackItem)
def create_feedback(payload: FeedbackImportRequest) -> FeedbackItem:
    return import_feedback(payload)


@app.get("/feedback/{item_id}/analysis", response_model=AIAnalysis)
def get_analysis(item_id: int) -> AIAnalysis:
    analysis = analysis_store.get(item_id)
    if analysis is None:
        raise HTTPException(status_code=404, detail="Feedback analysis not found")
    return analysis


@app.get("/themes", response_model=list[ThemeSummary])
def get_themes() -> list[ThemeSummary]:
    return summarize_themes(feedback_store, [analysis_store[item.id] for item in feedback_store])


@app.get("/priorities", response_model=list[PriorityScore])
def get_priorities() -> list[PriorityScore]:
    grouped: dict[str, list[FeedbackItem]] = {}
    for item in feedback_store:
        theme = analysis_store[item.id].theme
        grouped.setdefault(theme, []).append(item)
    priorities = []
    for theme, items in grouped.items():
        priorities.append(
            build_priority_score(theme, items, [analysis_store[item.id] for item in items])
        )
    priorities.sort(key=lambda score: score.final_score, reverse=True)
    return priorities


@app.get("/reports/weekly", response_model=WeeklyReport)
def weekly_report() -> WeeklyReport:
    themes = get_themes()
    priorities = get_priorities()
    top_themes = themes[:4]
    summary = "Product feedback is concentrated around a few high-urgency themes. The highest priority areas are the ones affecting enterprise workflows, billing, and onboarding."
    return WeeklyReport(
        generated_at=datetime.now(timezone.utc),
        executive_summary=summary,
        key_themes=top_themes,
        top_priorities=priorities[:4],
    )


@app.get("/dashboard", response_model=DashboardPayload)
def dashboard() -> DashboardPayload:
    themes = get_themes()
    priorities = get_priorities()
    report = weekly_report()
    overview = {
        "feedback_count": len(feedback_store),
        "theme_count": len(themes),
        "high_priority_count": len([score for score in priorities if score.final_score >= 0]),
        "enterprise_signals": len([item for item in feedback_store if item.segment.lower() == "enterprise"]),
    }
    return DashboardPayload(overview=overview, themes=themes, priorities=priorities, report=report)
