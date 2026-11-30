import pytest

from repophantom.analyzer import RequestAnalyzer
from repophantom.models import Category, Priority, SupportRequest


def test_billing_request_is_routed_to_finance() -> None:
    result = RequestAnalyzer().analyze(
        SupportRequest("Refund request", "I was charged twice for my invoice.")
    )

    assert result.category is Category.BILLING
    assert result.suggested_team == "Finance Support"
    assert result.priority is Priority.NORMAL


def test_urgent_technical_request_gets_high_priority() -> None:
    result = RequestAnalyzer().analyze(
        SupportRequest("Service broken", "Urgent: production is down after an error.")
    )

    assert result.category is Category.TECHNICAL
    assert result.priority is Priority.HIGH


@pytest.mark.parametrize(
    ("subject", "message", "expected"),
    [("   ", "A message", "subject"), ("A subject", "  ", "message")],
)
def test_empty_input_is_rejected(subject: str, message: str, expected: str) -> None:
    with pytest.raises(ValueError, match=expected):
        RequestAnalyzer().analyze(SupportRequest(subject, message))
