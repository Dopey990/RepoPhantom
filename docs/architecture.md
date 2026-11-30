# RepoPhantom — architecture

RepoPhantom keeps the application boundary deliberately small:

1. `SupportRequest` and `AnalysisResult` define the data exchanged by the pipeline.
2. `RequestAnalyzer` validates input and delegates classification.
3. `LLMClient` is the provider contract. A real provider adapter could be added without changing the application service.
4. `LocalDemoClient` provides deterministic, offline behavior for the example and its tests.

The repository does not make outbound network requests. Provider tokens are not required by the local demo. Credential-shaped strings in sample files are inert, synthetic decoys.
