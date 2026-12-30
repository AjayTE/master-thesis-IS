# Independent passage-control pilot v1

**Status:** source-verified stratified development sample. Not a benchmark; no human gold labels.

## Purpose

The seven records in the versioned proposition extraction pilot were derived from already identified normative-proposition candidates. They are useful development fixtures, but evaluation on those passages alone risks positive-selection bias. This addition contains ten passages selected from the full body text of the same two pinned HTTP Core documents through a separate deterministic procedure. It excludes the known seed-positive sections and does not reuse the seven seed spans.

The selection is designed to include ordinary exposition, modal-looking language whose function depends on context, and wording that may imply a requirement or permission without a BCP 14 entity. The implicit-boundary stratum is not a negative class; some examples may be normative after human interpretation.

## Pinned source documents

| Episode | Document | Commit date | Eligible pool after filters |
|---|---|---|---|
| HTTP-003 | HTTP Caching | 2020-11-12 | 39 descriptive; 30 ambiguous-modal; 3 implicit-boundary |
| HTTP-004 | HTTP Semantics | 2019-09-04 | 157 descriptive; 105 ambiguous-modal; 9 implicit-boundary |

The complete source XML is pinned by commit and SHA-256 in the manifest. Upstream files:

- https://raw.githubusercontent.com/httpwg/http-core/5c377a6f720fef7e485ae59282399e0770d119ea/draft-ietf-httpbis-cache-latest.xml
- https://raw.githubusercontent.com/httpwg/http-core/efb66fc82a3fc8402eed7521d6cf0b198d989448/draft-ietf-httpbis-semantics-latest.xml

## Sampling protocol

The unit is one complete RFCXML t paragraph in an anchored section. Eligible passages contain 15–50 whitespace-delimited words after conservative inline-markup removal, begin like a complete sentence, end with sentence punctuation, and contain no BCP 14 XML entity. The sampler excludes the introductory BCP 14 definition section and previously used seed sections: validation.response in HTTP-003, and uri/http.uri/https.uri in HTTP-004.

Three mutually exclusive lexical strata are used. Lowercase/plain-text cues (can, could, may, might, should, must and related forms) take precedence as ambiguous-modal. Otherwise phrases such as required, necessary, prohibited, permitted and only if define the implicit-boundary stratum. Remaining eligible paragraphs form the descriptive stratum. These are selection rules, not normative annotations.

Within each document and stratum, candidates are ranked by ascending SHA-256 of:

    normtrace-control-sampling-v1\0episode_id\0commit_sha\0section_anchor\0line_start

Two descriptive, two ambiguous-modal and one implicit-boundary passage are selected per document. The resulting set contains ten rows: four descriptive, four ambiguous-modal and two implicit-boundary. Stratum and rank metadata are kept in the separate researcher manifest; they are not included in the extraction JSONL.

This is a deterministic stratified sample from two purposively selected documents, not a probability sample of all HTTP Core text. A modal expression can be descriptive, and a boundary expression can be a genuine requirement. Semantic status must be determined through later human annotation.

## Provenance and reuse

Each input preserves the exact RFCXML paragraph fragment including markup and whitespace. It records the document blob URI, version commit, date, section/line locator and exact-fragment SHA-256. Discussion source-record and evidence IDs are empty because these are document passages, not reconstructed issue/PR events. A separate input schema explicitly permits these empty arrays while keeping the records compatible with the shared rule-based and LLM extraction runners.

For a local rebuild, place the pinned source files in the ignored raw-data directory:

    curl -L 'https://raw.githubusercontent.com/httpwg/http-core/5c377a6f720fef7e485ae59282399e0770d119ea/draft-ietf-httpbis-cache-latest.xml' -o data/raw/http003-cache-latest.xml
    curl -L 'https://raw.githubusercontent.com/httpwg/http-core/efb66fc82a3fc8402eed7521d6cf0b198d989448/draft-ietf-httpbis-semantics-latest.xml' -o data/raw/http004-semantics-latest.xml

Then run from the repository root:

    python normative_change_lab/scripts/build_independent_passage_controls.py --check

Use --overwrite only for an intentional regeneration. The builder checks the full-file source hashes before sampling.

The same JSONL can be passed to run_rule_based_proposition_extraction.py. It can also be passed to the LLM runner, but no model inference is part of this milestone. Any provider call requires separate explicit approval and may have a cost.

## Evaluation boundary

- 10 passage inputs from 2 source documents.
- 0 human-adjudicated reference labels.
- 0 gold-labelled negatives and 0 gold-labelled positives.
- No precision, recall, F1, accuracy, agreement or generalisation result can be computed from this pilot.

The next evaluation step is blind independent annotation of whether each passage contains a normative proposition and, where applicable, its exact span and semantic dimensions. Keep human labels separate from the machine-facing inputs and from these sampling strata.
