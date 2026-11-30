"""RepoPhantom data models shared by the analysis pipeline."""

from dataclasses import dataclass
from enum import Enum


class Category(str, Enum):
    BILLING = "billing"
    TECHNICAL = "technical"
    ACCOUNT = "account"
    GENERAL = "general"


class Priority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"


@dataclass(frozen=True, slots=True)
class SupportRequest:
    subject: str
    message: str


@dataclass(frozen=True, slots=True)
class AnalysisResult:
    category: Category
    priority: Priority
    summary: str
    suggested_team: str
