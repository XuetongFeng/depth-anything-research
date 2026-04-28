#!/usr/bin/env python3
"""Validate a Depth Anything evaluation manifest."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


REQUIRED_EVAL_KEYS = {
    "id",
    "input_type",
    "path",
    "bucket",
    "target_depth_type",
    "encoder",
    "notes",
}

VALID_INPUT_TYPES = {"image", "video"}
VALID_ENCODERS = {"vits", "vitb", "vitl", "vitg"}


def validate_manifest(path: Path) -> None:
    manifest = json.loads(path.read_text(encoding="utf-8"))

    for key in ("project", "version", "model_family", "evaluations", "outputs"):
        if key not in manifest:
            raise SystemExit(f"manifest missing key: {key}")

    if manifest["project"] != "depth-anything-research":
        raise SystemExit("project must be depth-anything-research")

    evaluations = manifest["evaluations"]
    if not isinstance(evaluations, list) or not evaluations:
        raise SystemExit("evaluations must be a non-empty list")

    seen_ids: set[str] = set()
    for index, item in enumerate(evaluations, start=1):
        missing = REQUIRED_EVAL_KEYS - item.keys()
        if missing:
            raise SystemExit(f"evaluation #{index} missing keys: {sorted(missing)}")
        if item["id"] in seen_ids:
            raise SystemExit(f"duplicate evaluation id: {item['id']}")
        seen_ids.add(item["id"])
        if item["input_type"] not in VALID_INPUT_TYPES:
            raise SystemExit(f"{item['id']}: invalid input_type")
        if item["encoder"] not in VALID_ENCODERS:
            raise SystemExit(f"{item['id']}: invalid encoder")

    print(f"Validated {len(evaluations)} evaluation entries.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "manifest",
        nargs="?",
        default="configs/eval_manifest.example.json",
        help="Path to evaluation manifest JSON.",
    )
    args = parser.parse_args()
    validate_manifest(Path(args.manifest))


if __name__ == "__main__":
    main()

