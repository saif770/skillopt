"""Generate the expanded Python SkillOpt benchmark.

Usage:
    python scripts/generate_benchmark.py

Writes:
    benchmarks/python/{train,val,test}/items.json
    benchmarks/python/statistics.json
"""
from __future__ import annotations

import json
import os
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / "benchmarks" / "python"
TASKS_DIR = ROOT / "scripts" / "benchmark_tasks"

def _task(tid, category, difficulty, description, test_code, solution, starter_code="", hints=None):
    return {
        "id": tid,
        "task_type": category,
        "difficulty": difficulty,
        "description": description,
        "starter_code": starter_code,
        "test_code": test_code,
        "solution": solution,
        "hints": hints or [],
    }

def load_all_tasks():
    all_tasks = []
    for f in sorted(TASKS_DIR.glob("*.py")):
        if f.name.startswith("_"):
            continue
        mod_name = f.stem
        import importlib.util
        spec = importlib.util.spec_from_file_location(mod_name, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if hasattr(mod, "get_tasks"):
            tasks = mod.get_tasks()
            all_tasks.extend(tasks)
            print(f"  Loaded {len(tasks)} tasks from {f.name}")
    return all_tasks

def validate(tasks):
    ids = [t["id"] for t in tasks]
    assert len(ids) == len(set(ids)), f"Duplicate IDs found: {[i for i in ids if ids.count(i) > 1]}"
    for t in tasks:
        assert t["id"], f"Empty ID in task"
        assert t["task_type"], f"Empty task_type in {t['id']}"
        assert t["difficulty"] in ("easy", "medium", "hard", "expert"), f"Invalid difficulty in {t['id']}: {t['difficulty']}"
        assert t["description"], f"Empty description in {t['id']}"
        assert t["test_code"], f"Empty test_code in {t['id']}"
        assert t["solution"], f"Empty solution in {t['id']}"
    descs = [t["description"] for t in tasks]
    assert len(descs) == len(set(descs)), "Duplicate descriptions found"
    print(f"  Validation passed: {len(tasks)} unique tasks")

def split_tasks(tasks, seed=42):
    rng = random.Random(seed)
    by_cat = {}
    for t in tasks:
        by_cat.setdefault(t["task_type"], []).append(t)
    train, val, test = [], [], []
    for cat, cat_tasks in by_cat.items():
        rng.shuffle(cat_tasks)
        n = len(cat_tasks)
        n_test = max(1, round(n * 0.10))
        n_val = max(1, round(n * 0.15))
        n_train = n - n_val - n_test
        assert n_train >= 1, f"Not enough {cat} tasks for train split"
        train.extend(cat_tasks[:n_train])
        val.extend(cat_tasks[n_train:n_train + n_val])
        test.extend(cat_tasks[n_train + n_val:])
    return train, val, test

def write_split(split_dir, items):
    os.makedirs(split_dir, exist_ok=True)
    path = os.path.join(split_dir, "items.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

def write_stats(tasks, train, val, test):
    stats = {
        "total": len(tasks),
        "train": len(train),
        "val": len(val),
        "test": len(test),
        "categories": dict(Counter(t["task_type"] for t in tasks)),
        "difficulties": dict(Counter(t["difficulty"] for t in tasks)),
        "train_categories": dict(Counter(t["task_type"] for t in train)),
        "val_categories": dict(Counter(t["task_type"] for t in val)),
        "test_categories": dict(Counter(t["task_type"] for t in test)),
        "overlapping_ids": list(set(t["id"] for t in train) & set(t["id"] for t in val) & set(t["id"] for t in test)),
    }
    path = os.path.join(str(BENCH), "statistics.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)
    print(f"\n{'='*60}")
    print(f"  STATISTICS")
    print(f"{'='*60}")
    print(f"  Total tasks: {stats['total']}")
    print(f"  Train: {stats['train']}  Val: {stats['val']}  Test: {stats['test']}")
    print(f"\n  Categories:")
    for cat, count in sorted(stats["categories"].items()):
        print(f"    {cat:30s}: {count}")
    print(f"\n  Difficulties:")
    for diff, count in sorted(stats["difficulties"].items()):
        pct = count / stats["total"] * 100
        print(f"    {diff:10s}: {count:4d} ({pct:.1f}%)")
    if stats["overlapping_ids"]:
        print(f"\n  WARNING: Overlapping IDs: {stats['overlapping_ids']}")
    else:
        print(f"\n  No overlapping IDs between splits.")

def main():
    print("Loading tasks...")
    tasks = load_all_tasks()
    if not tasks:
        print("ERROR: No tasks found!")
        sys.exit(1)
    print(f"  Total: {len(tasks)} tasks")
    print("\nValidating...")
    validate(tasks)
    print("\nSplitting...")
    train, val, test = split_tasks(tasks)
    print(f"  Train: {len(train)}  Val: {len(val)}  Test: {len(test)}")
    print("\nWriting files...")
    write_split(str(BENCH / "train"), train)
    write_split(str(BENCH / "val"), val)
    write_split(str(BENCH / "test"), test)
    write_stats(tasks, train, val, test)
    print(f"\n  Done! Files written to {BENCH}")

if __name__ == "__main__":
    main()
