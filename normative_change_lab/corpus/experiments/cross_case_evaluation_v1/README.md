# Cross-case evaluation v1

**Status:** design only; no new model runs or evaluation scores are claimed.

The canonical plan is [evaluation_plan_v1.json](evaluation_plan_v1.json). The readable protocol is [multi_case_evaluation_design_v2.md](../../docs/multi_case_evaluation_design_v2.md). The plan schema is in `normative_change_lab/schemas/cross_case_evaluation_plan.schema.json`; integrity tests are in `normative_change_lab/tests/test_cross_case_evaluation_plan_v1.py`.

The portfolio comprises five purposively selected HTTP Core cases, 37 claims, 49 episode evidence records, 82 researcher-ratified proposition references, 135 direct shared-evidence pointers, eight contextual-only pointers, 36 discussion-to-claim units/39 links in HTTP-004 and HTTP-006, and 32 proposition-lineage edges in four cases. The proposition reference set is explicitly partial; independent proposition-span reliability remains a required gate.

Do not compute one composite score, infer a population false-positive rate from the single HTTP-010 negative control, or call the portfolio held out. The LLM runner has not been used for live inference; no paid API use is assumed. The plan is hash-pinned to source/reference artifacts as of 2027-01-01.