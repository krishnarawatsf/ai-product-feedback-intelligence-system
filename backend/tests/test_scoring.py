from app.main import FeedbackImportRequest, analysis_store, feedback_store, get_priorities, get_themes, import_feedback
from app.scoring import analyze_feedback


def reset_state() -> None:
    feedback_store.clear()
    analysis_store.clear()


def test_analyze_feedback_detects_billing_urgency_and_churn_risk() -> None:
    reset_state()
    item = FeedbackImportRequest(
        source="support",
        customer="Acme",
        segment="enterprise",
        product_area="billing",
        text="The billing export is broken and our finance team is blocked every month.",
    )
    created = import_feedback(item)
    analysis = analyze_feedback(created)

    assert analysis.theme == "billing"
    assert analysis.sentiment == "negative"
    assert analysis.urgency == "critical"
    assert analysis.churn_risk_score >= 0.7


def test_priority_queue_sorts_highest_value_theme_first() -> None:
    reset_state()
    import_feedback(
        FeedbackImportRequest(
            source="support",
            customer="Acme",
            segment="enterprise",
            product_area="billing",
            text="The billing export is broken and our finance team is blocked every month.",
        )
    )
    import_feedback(
        FeedbackImportRequest(
            source="survey",
            customer="Orbit",
            segment="mid-market",
            product_area="search",
            text="We need better search filters so analysts can find customer records faster.",
        )
    )

    priorities = get_priorities()

    assert priorities[0].theme == "billing"
    assert priorities[0].final_score >= priorities[-1].final_score


def test_theme_summary_returns_all_grouped_issues() -> None:
    reset_state()
    import_feedback(
        FeedbackImportRequest(
            source="support",
            customer="Acme",
            segment="enterprise",
            product_area="billing",
            text="The billing export is broken and our finance team is blocked every month.",
        )
    )
    import_feedback(
        FeedbackImportRequest(
            source="feature_request",
            customer="Orbit",
            segment="mid-market",
            product_area="search",
            text="We need better search filters so analysts can find customer records faster.",
        )
    )

    themes = get_themes()

    assert {theme.theme for theme in themes} == {"billing", "search"}