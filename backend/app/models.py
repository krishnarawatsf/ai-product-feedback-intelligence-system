from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class FeedbackSource(str, Enum):
    support = "support"
    app_review = "app_review"
    feature_request = "feature_request"
    survey = "survey"
    interview = "interview"


class FeedbackItem(BaseModel):
    id: int
    source: FeedbackSource
    customer: str
    segment: str
    product_area: str
    text: str
    created_at: datetime


class AIAnalysis(BaseModel):
    sentiment: str
    urgency: str
    theme: str
    pain_point: str
    extracted_features: list[str] = Field(default_factory=list)
    churn_risk_score: float
    confidence: float


class PriorityScore(BaseModel):
    theme: str
    reach: float
    impact: float
    confidence: float
    effort: float
    strategic_fit: float
    churn_weight: float
    revenue_weight: float
    rice_score: float
    final_score: float


class ThemeSummary(BaseModel):
    theme: str
    count: int
    sentiment: str
    urgency: str
    sample_quotes: list[str]


class WeeklyReport(BaseModel):
    generated_at: datetime
    executive_summary: str
    key_themes: list[ThemeSummary]
    top_priorities: list[PriorityScore]


class FeedbackImportRequest(BaseModel):
    source: FeedbackSource
    customer: str
    segment: str
    product_area: str
    text: str


class DashboardPayload(BaseModel):
    overview: dict[str, Any]
    themes: list[ThemeSummary]
    priorities: list[PriorityScore]
    report: WeeklyReport
