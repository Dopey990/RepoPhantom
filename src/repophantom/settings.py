"""RepoPhantom environment-based application settings."""

from dataclasses import dataclass
import os


@dataclass(frozen=True, slots=True)
class Settings:
    provider: str = "mock"
    api_token: str | None = None

    @classmethod
    def from_env(cls) -> "Settings":
        """Load settings without requiring a dotenv dependency."""
        provider = os.getenv("LLM_PROVIDER", "mock").strip().lower() or "mock"
        token_name = {
            "openai": "TOKEN_OPENAI",
            "anthropic": "TOKEN_ANTHROPIC",
            "huggingface": "TOKEN_HUGGINGFACE",
            "openai-compatible": "OPENAI_API_KEY",
        }.get(provider)
        token = os.getenv(token_name) if token_name else None
        return cls(provider=provider, api_token=token)
