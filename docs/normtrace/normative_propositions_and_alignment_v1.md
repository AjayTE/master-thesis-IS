# Normative propositions and temporal alignment v1

**Status:** additive data contract and deterministic candidate generator. Not a completed extraction or semantic-change classifier.

## Why this layer exists

The existing episode bundle keeps historical claims, evidence items, and change summaries. Those objects must not be overloaded to store the text and structure of a requirement at a particular document version. This layer introduces two separate artifacts:

- **Normative proposition:** one candidate requirement statement in one identified document version.
- **Alignment candidate:** a proposed link between two proposition records from adjacent versions.

The proposition ID is version-specific. The optional requirement-family ID is a cross-version identity and must not be filled merely because two sentences look similar. The system can generate a stable version-specific ID from the episode, document, version, locator, and exact text.

## Proposition fields

Each JSONL record follows the JSON Schema in \`schemas/normative_proposition.schema.json\`.

| Field group | Fields | Meaning |
|---|---|---|
| Identity | \`proposition_id\`, \`episode_id\`, \`requirement_family_id\` | Version-specific item and optional adjudicated cross-version family |
| Document lineage | \`document_id\`, \`version_id\`, \`version_order\`, \`document_uri\`, \`commit_sha\`, \`section\`, \`document_locator\` | Exact version and location; \`commit_sha\` may be retained as an additional metadata field by importers |
| Exact source | \`surface_text\`, \`surface_sha256\`, \`modal_surface\`, \`modal_encoding\` | Verbatim requirement text and exact modal representation |
| Normative structure | \`force\`, \`actor\`, \`action\`, \`object\`, \`scope\`, \`condition\`, \`polarity\`, \`exception\` | Decomposed meaning dimensions; unknown values remain null or unclear |
| Provenance | \`evidence_ids\`, \`source_record_ids\` | Links to the existing episode evidence and normalized source-record layers |
| Epistemic status | \`annotation_status\`, \`extraction_method\`, \`confidence\` | Distinguishes candidate extraction from human review and adjudication |

\`force\` is a canonical class, while \`modal_surface\` preserves the literal surface (for example \`SHOULD NOT\` or \`&SHOULD-NOT;\`). The latter is not reconstructed from the former. \`modal_encoding\` distinguishes plain text from RFCXML entity encoding. This matters because the surface encoding and the semantic class are separate observations.

The schema validates record shape, identifiers, enums, list uniqueness, confidence range, and optional exact-surface hash. These checks do not establish that the text is normative, the decomposition is correct, or the cited evidence supports the record.

## Temporal candidate alignment

Run:

\`\`\`bash
python normative_change_lab/scripts/align_propositions.py \
  --propositions path/to/normative_propositions.jsonl \
  --output path/to/alignment_candidates.jsonl \
  --min-similarity 0.25 \
  --top-k-per-before 5
\`\`\`

The aligner:
1. validates the proposition records;
2. groups by episode and document;
3. orders document versions using explicit \`version_order\`;
4. compares only adjacent supplied versions;
5. proposes lexical candidates using sequence similarity and token Jaccard;
6. reports populated field differences and fields that could not be compared;
7. preserves multiple candidate links instead of forcing a one-to-one mapping.

Similarity scores are uncalibrated retrieval features, not probabilities. They do not establish identity, entailment, strengthening, weakening, or any other semantic direction. Every generated row is marked \`machine_suggested\`, \`unadjudicated\`, and \`unresolved\`. The output is a review queue for later human/LLM-assisted adjudication.

The current baseline does not automatically solve split/merge alignment, moved paragraphs, substantial paraphrase, or proposition boundaries spanning multiple sentences. These should be explicit benchmark cases, not silently guessed.

## Integration boundary

The proposition seed file now contains seven versioned machine candidates from HTTP-003 and HTTP-004. Their exact surfaces were checked against raw RFCXML files at the cited upstream commit SHAs; SHA-256 digests, section anchors, line locators, blob URLs, canonical Git patch source IDs, and episode evidence IDs are stored on each record. The HTTP-003 baseline version is anchored to the parent side of its first PR patch. These remain machine candidates, not human-reviewed or gold propositions. Existing raw source collections and human annotations remain separate.

## Next model-facing tasks

The next stage can use this contract for structured extraction and adjudication:
- extract exact proposition candidates from versioned RFCXML / draft text;
- compare rule-based, LLM-only, and hybrid extraction;
- record raw model output, parsed output, prompt/model/version, input hashes, and schema validation separately;
- compare candidate alignments with human reference alignments;
- evaluate each normative dimension and semantic-change dimension independently.

No model inference or empirical model evaluation is claimed by this layer.


## Human-adjudicated proposition pilot subset

A first human-adjudicated proposition reference set is now stored separately from machine candidates:

- `corpus/annotations/adjudicated_propositions_v1.jsonl` contains 16 records using the proposition v1 schema.
- `corpus/annotations/adjudicated_proposition_span_provenance_v1.jsonl` supplies the exact source spans, full raw RFCXML SHA-256 digests, pinned commit identifiers, Unicode-code-point offsets, line locators, annotator references, and adjudication method.
- Three context-inherited propositions are taken from the preceding `ought to` paragraph and linked to the later sentence that applies those considerations to stored and processed request data. The antecedent and application spans are independently recorded.
- All proposition records are marked `adjudicated`; all requirement-family IDs remain null. The data therefore supports proposition-level extraction evaluation, but it does not yet provide adjudicated cross-version identity or semantic-change labels.

The pilot is small and deliberately heterogeneous. It includes ordinary BCP 14 entities, plain-text `can`, double-negative permission, procedural imperative, coordinated modal scope, URI length recommendations, and contextual inheritance. The sample is useful for controlled error analysis, not for estimating corpus-wide performance.
