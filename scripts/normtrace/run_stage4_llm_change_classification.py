#!/usr/bin/env python3
"""Run the M4 contextual change classifier with a local Ollama model."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from normtrace.llm_change_classification import (
    DEFAULT_TASK_PROMPT,
    OllamaLocalProvider,
    run_llm_change_classification,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="qwen3.5:4b-q4_K_M")
    parser.add_argument("--base-url", default="http://127.0.0.1:11434")
    parser.add_argument("--timeout", type=float, default=600.0)
    parser.add_argument(
        "--prompt-file",
        type=Path,
        default=PROJECT_ROOT / "prompts/normative_change_classification_v1.md",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "results/stage4_llm_2027-01-02",
    )
    parser.add_argument(
        "--episodes",
        nargs="+",
        choices=["HTTP-006", "HTTP-007", "HTTP-010"],
        default=["HTTP-006", "HTTP-007", "HTTP-010"],
    )
    args = parser.parse_args()
    task_prompt = (
        args.prompt_file.read_text(encoding="utf-8")
        if args.prompt_file.exists()
        else DEFAULT_TASK_PROMPT
    )
    manifest = run_llm_change_classification(
        project_root=PROJECT_ROOT,
        output_dir=args.output_dir,
        provider=OllamaLocalProvider(args.base_url),
        model=args.model,
        base_url=args.base_url,
        timeout_seconds=args.timeout,
        episodes=args.episodes,
        task_prompt=task_prompt,
    )
    print("M4_LLM_SUMMARY=" + json.dumps(manifest, ensure_ascii=False, sort_keys=True))
    return 0 if (
        manifest["prediction_count"] == manifest["input_count"]
        and manifest["error_count"] == 0
    ) else 2


if __name__ == "__main__":
    raise SystemExit(main())
