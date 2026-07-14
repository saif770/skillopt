"""Run SkillOpt optimization for 5 iterations on the Python skill."""
import os
import sys
import json
import time

# Force UTF-8 output on Windows
os.environ["PYTHONIOENCODING"] = "utf-8"
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

# Load .env
env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
if os.path.exists(env_path):
    with open(env_path) as f:
        for line in f:
            line = line.strip()
            if line.startswith("export "):
                line = line[7:]
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                os.environ[k.strip()] = v.strip()

# Ensure project root on path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from skillopt.config import load_config, flatten_config
from skillopt.engine.trainer import ReflACTTrainer
from skillopt.envs.python.adapter import PythonBenchmarkAdapter
from skillopt.model.azure_openai import (
    configure_azure_openai,
    set_target_deployment,
    set_optimizer_deployment,
    get_token_summary,
)

# Configure model
print("Configuring model...")
configure_azure_openai(
    endpoint=os.environ.get("AZURE_OPENAI_ENDPOINT", ""),
    api_key=os.environ.get("AZURE_OPENAI_API_KEY", ""),
    auth_mode=os.environ.get("AZURE_OPENAI_AUTH_MODE", "openai_compatible"),
)
set_target_deployment("auto")
set_optimizer_deployment("auto")

# Load config
print("Loading config...")
cfg = load_config(os.path.join(project_root, "configs", "python_skill.yaml"))
flat = flatten_config(cfg)

# Create adapter
print("Creating adapter...")
adapter = PythonBenchmarkAdapter(
    split_dir=flat.get("split_dir", ""),
    split_mode=flat.get("split_mode", "split_dir"),
    workers=4,
    max_completion_tokens=16384,
)

# Set up output directory
import datetime
out_root = os.path.join(
    project_root,
    "outputs",
    f"python_optimization_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
)
flat["out_root"] = out_root

print(f"Output: {out_root}")
print(f"Config: epochs={flat.get('num_epochs')} batch_size={flat.get('batch_size')} accum={flat.get('accumulation')}")

# Run training
print("\n=== STARTING OPTIMIZATION ===")
t0 = time.time()

trainer = ReflACTTrainer(flat, adapter)
summary = trainer.train()

elapsed = time.time() - t0
print(f"\n=== OPTIMIZATION COMPLETE ({elapsed:.1f}s) ===")

# Parse results
history_path = os.path.join(out_root, "history.json")
if os.path.exists(history_path):
    with open(history_path) as f:
        history = json.load(f)
    print(f"\nHistory entries: {len(history)}")
    for rec in history:
        step = rec.get("step", "?")
        cs = rec.get("current_score", "?")
        bs = rec.get("best_score", "?")
        accepted = rec.get("accepted", "?")
        reason = rec.get("rejection_reason", "")
        print(f"  Step {step}: score={cs} best={bs} accepted={accepted} reason={reason}")

# Check best skill
best_path = os.path.join(out_root, "best_skill.md")
if os.path.exists(best_path):
    with open(best_path) as f:
        best_skill = f.read()
    print(f"\nBest skill: {len(best_skill)} chars")

# Check skill versions
skills_dir = os.path.join(out_root, "skills")
if os.path.isdir(skills_dir):
    skills = sorted(os.listdir(skills_dir))
    print(f"Skill versions: {skills}")

# Token summary
tokens = get_token_summary()
print(f"\nToken usage: {json.dumps(tokens.get('_total', {}), indent=2)}")

print(f"\nOutput directory: {out_root}")
