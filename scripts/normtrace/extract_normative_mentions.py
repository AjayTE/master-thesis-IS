#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.normative import extract_candidate_sentences


def main():
    p = argparse.ArgumentParser(description="Extract candidate normative sentences from a JSONL file with text fields")
    p.add_argument("--input", required=True, help="JSONL file with id and text fields")
    p.add_argument("--output", required=True, help="Output JSONL path")
    args = p.parse_args()
    count = 0
    with Path(args.input).open(encoding="utf-8") as source, Path(args.output).open("w", encoding="utf-8") as target:
        for line_no, line in enumerate(source, 1):
            if not line.strip():
                continue
            record = json.loads(line)
            if not isinstance(record, dict) or "text" not in record:
                raise ValueError(f"Line {line_no}: expected a JSON object with a text field")
            for i, sentence in enumerate(extract_candidate_sentences(str(record["text"]))):
                output = {"record_id": record.get("id", str(line_no)), "sentence_index": i, **sentence}
                target.write(json.dumps(output, ensure_ascii=False) + "\n")
                count += 1
    print(json.dumps({"candidate_sentences": count, "output": args.output}, indent=2))

if __name__ == "__main__": main()
