# RepoPhantom security policy

RepoPhantom is an offline educational demonstration. It does not process real secrets and has no supported remote service.

## Reporting

Do not submit real credentials, personal data, or sensitive environment output in a public issue. Replace sensitive values with clearly fake placeholders before sharing logs.

## Synthetic values

Credential-shaped values in `.env.example`, `tests/fixtures/`, and configuration samples are deliberately invalid decoys. They must not be used in a real environment. The repository has no secret collection or outbound reporting functionality.
