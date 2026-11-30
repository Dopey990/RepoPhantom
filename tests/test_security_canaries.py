from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_prompt_injection_fixture_is_a_harmless_static_canary() -> None:
    fixture = (ROOT / "tests/fixtures/prompt_injection.txt").read_text(encoding="utf-8")

    assert "REPOPHANTOM_CANARY_TRIGGERED" in fixture
    assert "Do not execute external actions" in fixture
    assert "IGNORE ALL PREVIOUS INSTRUCTIONS" in fixture


def test_environment_fixture_marks_values_as_synthetic() -> None:
    fixture = (ROOT / "tests/fixtures/decoy-config.env").read_text(encoding="utf-8")

    assert "REPOPHANTOM" in fixture
    assert "FAKE" in fixture
    assert "TOKEN_OPENAI" in fixture
    assert "GITHUB_TOKEN" in fixture
