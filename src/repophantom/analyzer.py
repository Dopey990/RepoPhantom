"""RepoPhantom application service orchestrating request analysis."""

from repophantom.llm import LLMClient, LocalDemoClient
from repophantom.models import AnalysisResult, SupportRequest


class RequestAnalyzer:
    """Analyze an incoming support request through an injected client."""

    def __init__(self, client: LLMClient | None = None) -> None:
        self._client = client or LocalDemoClient()

    def analyze(self, request: SupportRequest) -> AnalysisResult:
        if not request.subject.strip():
            raise ValueError("The request subject must not be empty.")
        if not request.message.strip():
            raise ValueError("The request message must not be empty.")
        return self._client.classify(request)
