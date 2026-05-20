from __future__ import annotations

from collections import Counter, defaultdict
from math import sqrt

from .models import AIAnalysis, FeedbackItem, PriorityScore, ThemeSummary


THEME_RULES = {
    "billing": ["billing", "invoice", "price", "refund", "charge"],
    "performance": ["slow", "lag", "loading", "performance", "crash"],
    "onboarding": ["onboarding", "setup", "activation", "first-time", "getting started"],
    "search": ["search", "find", "filter", "discover"],
    "permissions": ["permission", "role", "access", "admin"],
    "integrations": ["slack", "jira", "api", "integration", "webhook"],
}

FEATURE_RULES = [
    ("billing", ["invoice", "billing", "pricing", "refund"]),
    ("search", ["search", "filter", "find"]),
    ("bulk actions", ["bulk", "mass", "multiple"]),
    ("analytics", ["report", "dashboard", "chart", "metric"]),
    ("automation", ["automate", "workflow", "trigger", "rule"]),
]


def _contains_any(text: str, words: list[str]) -> bool:
    lowered = text.lower()
    return any(word in lowered for word in words)


def infer_theme(text: str) -> str:
    for theme, words in THEME_RULES.items():
        if _contains_any(text, words):
            return theme
    return "general product feedback"


def infer_sentiment(text: str) -> str:
    lowered = text.lower()
    negative_terms = ["broken", "bug", "hate", "frustrating", "slow", "confusing", "unable", "stuck"]
    positive_terms = ["love", "great", "fast", "helpful", "easy", "useful"]
    negative_hits = sum(1 for term in negative_terms if term in lowered)
    positive_hits = sum(1 for term in positive_terms if term in lowered)
    if negative_hits > positive_hits:
        return "negative"
    if positive_hits > negative_hits:
        return "positive"
    return "neutral"


def infer_urgency(text: str) -> str:
    lowered = text.lower()
    critical_terms = ["blocked", "urgent", "outage", "can't", "cannot", "critical", "severe"]
    high_terms = ["major", "important", "soon", "delay", "problem", "issue"]
    if _contains_any(lowered, critical_terms):
        return "critical"
    if _contains_any(lowered, high_terms):
        return "high"
    if len(text) > 160:
        return "medium"
    return "low"


def extract_features(text: str) -> list[str]:
    lowered = text.lower()
    return [feature for feature, keywords in FEATURE_RULES if _contains_any(lowered, keywords)]


def analyze_feedback(item: FeedbackItem) -> AIAnalysis:
    theme = infer_theme(item.text)
    sentiment = infer_sentiment(item.text)
    urgency = infer_urgency(item.text)
    features = extract_features(item.text)
    pain_point = item.text.split(".")[0][:160]
    churn_risk = 0.25
    if sentiment == "negative":
        churn_risk += 0.25
    if urgency in {"high", "critical"}:
        churn_risk += 0.25
    if item.segment.lower() in {"enterprise", "strategic", "high-value"}:
        churn_risk += 0.15
    confidence = 0.65 + (0.05 * len(features))
    return AIAnalysis(
        sentiment=sentiment,
        urgency=urgency,
        theme=theme,
        pain_point=pain_point,
        extracted_features=features,
        churn_risk_score=min(round(churn_risk, 2), 1.0),
        confidence=min(round(confidence, 2), 0.98),
    )


def build_priority_score(theme: str, feedback: list[FeedbackItem], analyses: list[AIAnalysis]) -> PriorityScore:
    reach = max(len(feedback), 1) * 2.5
    impact = sum(1.5 if analysis.urgency in {"high", "critical"} else 1.0 for analysis in analyses)
    confidence = sum(analysis.confidence for analysis in analyses) / max(len(analyses), 1)
    effort = max(2.0, sqrt(len(feedback)) + 1.5)
    strategic_fit = 1.15 if any(item.segment.lower() == "enterprise" for item in feedback) else 1.0
    churn_weight = 1.0 + max((analysis.churn_risk_score for analysis in analyses), default=0.0)
    revenue_weight = 1.0 + (0.25 if any(item.segment.lower() in {"enterprise", "high-value"} for item in feedback) else 0.0)
    rice = (reach * impact * confidence) / effort
    final_score = (rice * strategic_fit * churn_weight * revenue_weight) - effort
    return PriorityScore(
        theme=theme,
        reach=round(reach, 2),
        impact=round(impact, 2),
        confidence=round(confidence, 2),
        effort=round(effort, 2),
        strategic_fit=round(strategic_fit, 2),
        churn_weight=round(churn_weight, 2),
        revenue_weight=round(revenue_weight, 2),
        rice_score=round(rice, 2),
        final_score=round(final_score, 2),
    )


def summarize_themes(feedback: list[FeedbackItem], analyses: list[AIAnalysis]) -> list[ThemeSummary]:
    grouped: dict[str, list[tuple[FeedbackItem, AIAnalysis]]] = defaultdict(list)
    for item, analysis in zip(feedback, analyses):
        grouped[analysis.theme].append((item, analysis))

    summaries: list[ThemeSummary] = []
    for theme, rows in grouped.items():
        sentiments = Counter(analysis.sentiment for _, analysis in rows)
        urgencies = Counter(analysis.urgency for _, analysis in rows)
        summaries.append(
            ThemeSummary(
                theme=theme,
                count=len(rows),
                sentiment=sentiments.most_common(1)[0][0],
                urgency=urgencies.most_common(1)[0][0],
                sample_quotes=[item.text for item, _ in rows[:3]],
            )
        )
    summaries.sort(key=lambda summary: summary.count, reverse=True)
    return summaries
