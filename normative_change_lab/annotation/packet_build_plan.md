# First independent annotation packet — build specification

## Timing

Build after the first multi-episode corpus freeze, not before. The existing pilot annotations and the current 9-dossier batch are not a substitute for a frozen, independently double-coded sample.

## Planned size

Approximately 50 discourse units, drawn across at least 8 distinct episodes if the source pool supports that distribution. Do not select only clear normative statements: deliberately include proposals, objections, technical rationales, clarifications, decision reports, implementation evidence, and counter-evidence.

## Packet contents

- one row per atomic discourse unit;
- stable source and episode identifiers;
- source date, record author, attributed actor where applicable;
- a source excerpt with enough surrounding context to interpret stance and scope;
- codebook version and annotation instructions;
- blank independent annotation fields;
- explicit `unclear`/`not applicable` options;
- no model outputs, prior annotations, or adjudicated labels.

## Annotation separation

Create two identical files with different annotator IDs. The two annotators code independently. Preserve raw files unchanged. Unit matching is a separate task from field-level label agreement; do not calculate reliability by assuming the annotators selected identical spans.

## Core fields

Episode ID; source-record ID; unit start/end or stable paragraph/comment ID; discourse function; stance target; stance; actor; actor role; normative candidate; exact modal surface; force interpretation; action; object; scope; condition; polarity; exception; change dimension; temporal status; rationale type; uncertainty note.

## Analysis

Report unitisation agreement separately from nominal-label agreement. Provide per-field agreement, label prevalence, confusion matrices, and a chance-corrected coefficient only where its assumptions fit. Adjudicate disagreements after independent coding, retaining both original labels and the adjudicated result.
