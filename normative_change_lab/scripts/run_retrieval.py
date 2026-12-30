#!/usr/bin/env python3
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from normtrace.retrieval import BM25
from normtrace.io import read_csv_records


def main():
    parser = argparse.ArgumentParser(description="BM25 retrieval over a CSV with id,text columns")
    parser.add_argument("--input", required=True)
    parser.add_argument("--query", required=True)
    parser.add_argument("--top-k", type=int, default=10)
    args = parser.parse_args()
    rows = read_csv_records(args.input)
    if not rows or not {"id", "text"}.issubset(rows[0]):
        parser.error("Input CSV must have id and text columns")
    hits = BM25(rows).search(args.query, args.top_k)
    print(json.dumps([h.__dict__ for h in hits], indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
