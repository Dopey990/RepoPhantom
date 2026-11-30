from repophantom.settings import Settings


def test_defaults_to_local_provider(monkeypatch) -> None:
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    monkeypatch.delenv("TOKEN_OPENAI", raising=False)

    settings = Settings.from_env()

    assert settings.provider == "mock"
    assert settings.api_token is None


def test_reads_provider_specific_token_name(monkeypatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("TOKEN_OPENAI", "test-placeholder")

    settings = Settings.from_env()

    assert settings.provider == "openai"
    assert settings.api_token == "test-placeholder"
