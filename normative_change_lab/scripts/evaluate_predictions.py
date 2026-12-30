#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.evaluation import classification_metrics, evidence_link_metrics


def main():
    parser = argparse.ArgumentParser(description="Evaluate classification and evidence links from a JSON file")
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    result = {}
    if "classification" in payload:
        result["classification"] = classification_metrics(
            payload["classification"]["gold"], payload["classification"]["predicted"])
    if "evidence_links" in payload:
        result["evidence_links"] = evidence_link_metrics(
            payload["evidence_links"]["gold"], payload["evidence_links"]["predicted"])
    if not result:
        parser.error("Expected classification and/or evidence_links object")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
