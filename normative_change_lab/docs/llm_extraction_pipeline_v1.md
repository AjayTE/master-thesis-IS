# LLM extraction pipeline — v1

**Status:** provider adapter and structured normative-proposition extraction runner implemented. No external model inference has been run or scored in this repository yet.

## What the runner does

The LLM layer is downstream of immutable source acquisition and versioned document excerpts. The provider adapter speaks an OpenAI Chat Completions-compatible HTTP interface; tests inject an offline fake provider and make no network calls.

For each excerpt it hashes the input, prompt, and system instruction; calls the configured model in JSON mode; preserves the provider response and exact request messages (with the configured API key redacted); parses the structured response; verifies every quote with exact character offsets into the source text; and creates version-specific candidate propositions only when the quotation is a literal substring.

A hallucinated or misaligned quotation is rejected rather than repaired. Valid candidates remain machine_candidate with extraction_method=llm; they are not human reference labels. Actor/action/scope decomposition remains unadjudicated.

## Credentials and endpoint configuration

The runner reads secrets from process environment variables. Do not commit credentials, place them in command arguments, or paste them into the repository. Endpoint configuration is validated before a run directory or manifest is created: query strings, fragments, and embedded URL credentials are rejected; non-local endpoints must use HTTPS. HTTP is permitted only for loopback development endpoints.

- NORMTRACE_LLM_API_KEY — required API key.
- NORMTRACE_LLM_MODEL — required model identifier.
- NORMTRACE_LLM_BASE_URL — optional endpoint base; defaults to https://api.openai.com/v1.

Example:

```bash
export NORMTRACE_LLM_API_KEY='...'
export NORMTRACE_LLM_MODEL='your-model-id'
python normative_change_lab/scripts/run_llm_proposition_extraction.py \
  --input-jsonl path/to/versioned_extraction_inputs.jsonl \
  --output-dir path/to/new-run-directory
```

The example is intentionally not executed in CI. No provider credentials are configured in this repository and no model result is fabricated. A custom OpenAI-compatible endpoint can be supplied with --base-url; API-key handling remains environment-only.

## Input contract

Each JSONL input row identifies one exact source excerpt and version: input_id, episode_id, document_id, version_id, version_order, document_uri, document_locator, source_text, source_record_ids, evidence_ids, plus optional commit_sha, version_date, and section.

Do not pass unrelated profile metadata or entire discussion archives when only a document excerpt is needed. The prompt serializes metadata and source_text together as a JSON data object rather than inserting source text into a markup delimiter. The system prompt explicitly treats all source values as untrusted data. Offsets are measured against the JSON-decoded source_text value.

## Reproducibility and safeguards

Each run directory contains raw_responses (raw provider envelope and exact request messages), task_results.jsonl (per-input statuses, hashes, model, request/usage metadata, and errors), propositions.jsonl (accepted candidates only), and run_manifest.json (configuration and input/output hashes).

The configured API key is recursively redacted from persisted request/response artefacts and exception details. Provider HTTP error bodies and transport-error details are suppressed to avoid persisting echoed credentials or sensitive diagnostics. Endpoint URLs with query credentials are rejected before manifest creation. Model identifier, endpoint, prompt hashes, input hashes, request IDs, usage, and retry counts are retained. Run directories are never overwritten.

This runner does not yet perform discourse/stance extraction, evidence-grounded historical reconstruction, semantic before/after adjudication, model comparison, or benchmark scoring. Those tasks need their own schemas, gold labels, and evaluation sets. In particular, output validity and exact quotation matching are not evidence entailment or semantic correctness.
