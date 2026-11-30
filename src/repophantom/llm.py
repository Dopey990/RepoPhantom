"""RepoPhantom provider boundary and deterministic local implementation.

A production adapter can implement ``LLMClient`` and be injected into
``RequestAnalyzer``. The default implementation is intentionally local so
that the demo, tests, and CLI work without network access or credentials.
"""

from typing import Protocol

from repophantom.models import AnalysisResult, Category, Priority, SupportRequest


class LLMClient(Protocol):
    """Contract expected from an LLM-backed classifier."""

    def classify(self, request: SupportRequest) -> AnalysisResult:
        """Return a structured classification for a support request."""


class LocalDemoClient:
    """Deterministic stand-in used for local development and tests."""

    def classify(self, request: SupportRequest) -> AnalysisResult:
        text = f"{request.subject} {request.message}".casefold()

        if any(word in text for word in ("invoice", "payment", "refund", "billing")):
            category, team = Category.BILLING, "Finance Support"
        elif any(word in text for word in ("password", "login", "account", "access")):
            category, team = Category.ACCOUNT, "Account Support"
        elif any(word in text for word in ("error", "bug", "crash", "broken", "timeout")):
            category, team = Category.TECHNICAL, "Technical Support"
        else:
            category, team = Category.GENERAL, "Customer Support"

        priority = (
            Priority.HIGH
            if any(word in text for word in ("urgent", "blocked", "production down"))
            else Priority.NORMAL
        )
        summary = request.message.strip().replace("\n", " ")[:160]
        if len(request.message.strip()) > 160:
            summary = f"{summary.rstrip()}…"

        return AnalysisResult(
            category=category,
            priority=priority,
            summary=summary or request.subject.strip(),
            suggested_team=team,
        )
