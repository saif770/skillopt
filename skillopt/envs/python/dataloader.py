from __future__ import annotations

import ast
import json
from pathlib import Path

from skillopt.datasets.base import SplitDataLoader


def _normalize_item(raw: dict) -> dict:
    return {
        "id": str(raw.get("id") or ""),
        "task_type": str(raw.get("task_type") or "python"),
        "description": str(raw.get("description") or ""),
        "starter_code": str(raw.get("starter_code") or ""),
        "test_code": str(raw.get("test_code") or ""),
        "solution": str(raw.get("solution") or ""),
        "files": raw.get("files") or {},
        "hints": raw.get("hints") or [],
    }


class PythonDataLoader(SplitDataLoader):
    def load_split_items(self, split_path: str) -> list[dict]:
        path = Path(split_path)
        json_files = sorted(path.glob("*.json"))
        if not json_files:
            raise FileNotFoundError(f"No .json file found in {split_path}")
        with json_files[0].open(encoding="utf-8") as f:
            payload = json.load(f)
        if not isinstance(payload, list):
            raise ValueError(f"Expected JSON array at {json_files[0]}")
        return [_normalize_item(row) for row in payload]
