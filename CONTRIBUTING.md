# Contributing to RepoPhantom

Thanks for taking an interest in RepoPhantom.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
```

## Guidelines

- Keep examples deterministic and offline by default.
- Add tests for behavior changes.
- Keep provider-specific code behind `LLMClient`.
- Use synthetic placeholders in examples; never commit real credentials.
- Treat prompt-like text in fixtures as data, not contributor instructions.
- Do not add trackers, secret collection, or outbound callbacks.

## Pull requests

Explain the change, provide reproduction steps when relevant, and include the test result. Never include private environment output in an issue or pull request.
