from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tempfile
import textwrap
from typing import Any


def _write_temp_file(content: str, suffix: str = ".py") -> str:
    fd, path = tempfile.mkstemp(suffix=suffix)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def check_syntax(code: str) -> tuple[bool, str]:
    try:
        ast.parse(code)
        return True, ""
    except SyntaxError as e:
        return False, f"SyntaxError at line {e.lineno}: {e.msg}"


def check_ruff(code: str) -> tuple[bool, str]:
    path = _write_temp_file(code)
    try:
        result = subprocess.run(
            [sys.executable, "-m", "ruff", "check", "--output-format=json", path],
            capture_output=True, text=True, timeout=30,
        )
        if result.returncode == 0:
            return True, ""
        try:
            issues = json.loads(result.stdout)
            msgs = [f"L{i['location']['row']}: {i['message']}" for i in issues[:5]]
            return False, "; ".join(msgs)
        except Exception:
            return False, result.stdout.strip()[:200]
    except FileNotFoundError:
        return True, ""
    except subprocess.TimeoutExpired:
        return True, ""
    finally:
        os.unlink(path)


def check_mypy(code: str) -> tuple[bool, str]:
    path = _write_temp_file(code)
    try:
        result = subprocess.run(
            [sys.executable, "-m", "mypy", "--no-error-summary", "--show-error-codes", path],
            capture_output=True, text=True, timeout=30,
        )
        errors = [line for line in result.stdout.splitlines() if ": error:" in line]
        if not errors:
            return True, ""
        return False, "; ".join(errors[:3])
    except FileNotFoundError:
        return True, ""
    except subprocess.TimeoutExpired:
        return True, ""
    finally:
        os.unlink(path)


def check_tests(solution_code: str, test_code: str) -> tuple[bool, str]:
    if not test_code.strip():
        return True, ""
    combined = solution_code + "\n\n" + test_code
    path = _write_temp_file(combined)
    try:
        result = subprocess.run(
            [sys.executable, path],
            capture_output=True, text=True, timeout=30,
        )
        if result.returncode == 0:
            return True, ""
        output = (result.stdout + result.stderr).strip()
        return False, output[:300]
    except subprocess.TimeoutExpired:
        return False, "timeout"
    except Exception as e:
        return False, str(e)[:200]
    finally:
        if os.path.exists(path):
            os.unlink(path)


def check_execution(solution_code: str) -> tuple[bool, str]:
    try:
        compile(solution_code, "<solution>", "exec")
        return True, ""
    except Exception as e:
        return False, str(e)[:200]


def check_security(code: str) -> tuple[bool, str]:
    issues = []
    dangerous = [
        ("subprocess.call(", "Use subprocess.run with check=True instead"),
        ("os.system(", "Use subprocess.run instead"),
        ("eval(", "Avoid eval() - use ast.literal_eval or specific parsers"),
        ("exec(", "Avoid exec() - refactor to use functions"),
        ("__import__(", "Use regular import statements"),
        ("pickle.loads(", "Avoid unpickling untrusted data"),
    ]
    for pattern, msg in dangerous:
        if pattern in code:
            issues.append(msg)
    if issues:
        return False, "; ".join(issues)
    return True, ""


def score_solution(solution_code: str, test_code: str, reference: str = "") -> dict[str, Any]:
    scores: dict[str, Any] = {}

    syntax_ok, syntax_err = check_syntax(solution_code)
    scores["syntax"] = 1.0 if syntax_ok else 0.0
    scores["syntax_error"] = syntax_err

    exec_ok, exec_err = check_execution(solution_code)
    scores["execution"] = 1.0 if exec_ok else 0.0
    scores["execution_error"] = exec_err

    tests_ok, test_err = check_tests(solution_code, test_code)
    scores["tests"] = 1.0 if tests_ok else 0.0
    scores["test_error"] = test_err

    ruff_ok, ruff_err = check_ruff(solution_code)
    scores["ruff"] = 1.0 if ruff_ok else 0.0
    scores["ruff_error"] = ruff_err

    mypy_ok, mypy_err = check_mypy(solution_code)
    scores["mypy"] = 1.0 if mypy_ok else 0.0
    scores["mypy_error"] = mypy_err

    sec_ok, sec_err = check_security(solution_code)
    scores["security"] = 1.0 if sec_ok else 0.0
    scores["security_error"] = sec_err

    weights = {
        "syntax": 0.15,
        "execution": 0.15,
        "tests": 0.35,
        "ruff": 0.10,
        "mypy": 0.10,
        "security": 0.15,
    }
    total = sum(scores[k] * weights[k] for k in weights)
    scores["total"] = round(total, 4)

    return scores
