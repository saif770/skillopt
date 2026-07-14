from __future__ import annotations

import json
import os
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

from skillopt.envs.python.evaluator import score_solution
from skillopt.model import chat_target_messages


def _build_messages(
    item: dict,
    skill_content: str,
    *,
    diagnostic_mode: bool = False,
    diagnostic_instruction: str = "",
) -> list[dict]:
    skill_section = f"## Skill\n{skill_content.strip()}\n\n" if skill_content.strip() else ""

    task_parts = []
    if item.get("description"):
        task_parts.append(item["description"])
    if item.get("starter_code"):
        task_parts.append(f"## Starter Code\n```python\n{item['starter_code']}\n```")
    if item.get("hints"):
        task_parts.append("## Hints\n" + "\n".join(f"- {h}" for h in item["hints"]))

    user_text = "\n\n".join(task_parts)
    user_text += "\n\nProvide the complete solution as a single Python code block. Include all necessary imports and definitions."

    if diagnostic_mode and diagnostic_instruction.strip():
        user_text += f"\n\n## Training Readout\n{diagnostic_instruction.strip()}"

    system = (
        "You are an expert Python software engineer.\n\n"
        f"{skill_section}"
        "Solve the given coding task. Return only the complete Python solution "
        "inside a single ```python code block. Do not include explanations outside "
        "the code block."
    )

    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user_text},
    ]
    return messages, system, user_text


def _extract_code(text: str) -> str:
    markers = ["```python", "```py", "```"]
    code = text
    for start_marker in markers:
        start = code.find(start_marker)
        if start != -1:
            code = code[start + len(start_marker):]
            end = code.find("```")
            if end != -1:
                code = code[:end]
            return code.strip()
    return text.strip()


def process_one(
    item: dict,
    out_root: str,
    skill_content: str,
    *,
    max_completion_tokens: int = 16384,
    exec_timeout: int = 120,
    diagnostic_mode: bool = False,
    diagnostic_instruction: str = "",
) -> dict:
    item_id = str(item["id"])
    result = {
        "id": item_id,
        "task_type": item.get("task_type", "python"),
        "task_description": item.get("description", ""),
        "hard": 0,
        "soft": 0.0,
        "predicted_answer": "",
        "response": "",
        "fail_reason": "",
        "agent_ok": False,
        "n_turns": 1,
        "scores": {},
    }

    try:
        messages, system, user_text = _build_messages(
            item,
            skill_content,
            diagnostic_mode=diagnostic_mode,
            diagnostic_instruction=diagnostic_instruction,
        )

        resp_text, _ = chat_target_messages(
            messages=messages,
            max_completion_tokens=max_completion_tokens,
            retries=3,
            stage="rollout",
            timeout=exec_timeout,
        )

        result["response"] = resp_text
        result["agent_ok"] = True

        solution_code = _extract_code(resp_text)
        test_code = item.get("test_code", "")
        scores = score_solution(solution_code, test_code)
        result["scores"] = scores
        result["predicted_answer"] = solution_code
        result["hard"] = 1 if scores["total"] >= 0.8 else 0
        result["soft"] = scores["total"]

        if result["soft"] <= 0.0:
            failed_checks = [k for k in ("syntax", "execution", "tests", "ruff", "mypy", "security") if scores.get(k, 1.0) == 0.0]
            result["fail_reason"] = f"failed: {', '.join(failed_checks)}"

        pred_dir = os.path.join(out_root, "predictions", item_id)
        os.makedirs(pred_dir, exist_ok=True)

        eval_detail = (
            "[EVALUATION RESULT]\n"
            f"Task type: {item.get('task_type', 'python')}\n"
            f"Scores: syntax={scores.get('syntax')} execution={scores.get('execution')} "
            f"tests={scores.get('tests')} ruff={scores.get('ruff')} "
            f"mypy={scores.get('mypy')} security={scores.get('security')} "
            f"total={scores.get('total')}\n"
            f"Hard pass: {result['hard']}  Soft: {result['soft']:.3f}\n"
            f"Test error: {str(scores.get('test_error', ''))[:500]}\n"
            f"Execution error: {str(scores.get('execution_error', ''))[:500]}"
        )

        conversation = [
            {"role": "system", "content": system},
            {"role": "user", "content": user_text},
            {"role": "assistant", "content": resp_text},
            {"role": "system", "content": eval_detail},
        ]

        with open(os.path.join(pred_dir, "conversation.json"), "w", encoding="utf-8") as f:
            json.dump(conversation, f, ensure_ascii=False, indent=2)
        with open(os.path.join(pred_dir, "target_system_prompt.txt"), "w", encoding="utf-8") as f:
            f.write(system)
        with open(os.path.join(pred_dir, "target_user_prompt.txt"), "w", encoding="utf-8") as f:
            f.write(user_text)
        with open(os.path.join(pred_dir, "response.txt"), "w", encoding="utf-8") as f:
            f.write(resp_text)
        with open(os.path.join(pred_dir, "solution.py"), "w", encoding="utf-8") as f:
            f.write(solution_code)
        with open(os.path.join(pred_dir, "scores.json"), "w", encoding="utf-8") as f:
            json.dump(scores, f, indent=2)

    except Exception as e:
        result["fail_reason"] = f"error: {type(e).__name__}: {e}"

    return result


def run_batch(
    items: list[dict],
    out_root: str,
    skill_content: str,
    *,
    max_completion_tokens: int = 16384,
    exec_timeout: int = 120,
    workers: int = 4,
    diagnostic_mode: bool = False,
    diagnostic_instruction: str = "",
    task_timeout: int = 300,
) -> list[dict]:
    results_path = os.path.join(out_root, "results.jsonl")
    os.makedirs(out_root, exist_ok=True)

    done_ids: set[str] = set()
    existing: list[dict] = []
    if os.path.exists(results_path):
        with open(results_path, encoding="utf-8") as f:
            for line in f:
                try:
                    row = json.loads(line)
                    done_ids.add(str(row["id"]))
                    existing.append(row)
                except Exception:
                    continue

    pending = [item for item in items if str(item["id"]) not in done_ids]
    if not pending:
        return existing

    def _timeout_result(item: dict) -> dict:
        return {
            "id": str(item["id"]),
            "task_type": item.get("task_type", "python"),
            "task_description": item.get("description", ""),
            "hard": 0, "soft": 0.0,
            "predicted_answer": "", "response": "",
            "fail_reason": f"task-timeout-{task_timeout}s",
            "agent_ok": False, "n_turns": 1, "scores": {},
        }

    def _run_one(item: dict) -> dict:
        return process_one(
            item, out_root, skill_content,
            max_completion_tokens=max_completion_tokens,
            exec_timeout=exec_timeout,
            diagnostic_mode=diagnostic_mode,
            diagnostic_instruction=diagnostic_instruction,
        )

    total = len(existing) + len(pending)
    completed = len(existing)
    correct = sum(1 for r in existing if r.get("hard", 0))
    results = list(existing)

    with open(results_path, "a", encoding="utf-8") as outf:
        ex = ThreadPoolExecutor(max_workers=workers)
        try:
            futs = {ex.submit(_run_one, item): item for item in pending}
            pending_futs = set(futs)
            started_at = {str(item["id"]): time.time() for item in pending}

            while pending_futs:
                done, _ = wait(pending_futs, timeout=5, return_when=FIRST_COMPLETED)
                now = time.time()

                for fut in done:
                    pending_futs.discard(fut)
                    item = futs[fut]
                    try:
                        res = fut.result()
                    except Exception as exc:
                        res = _timeout_result(item)
                        res["fail_reason"] = f"unexpected: {type(exc).__name__}: {exc}"
                    results.append(res)
                    completed += 1
                    if res.get("hard", 0):
                        correct += 1
                    acc = correct / completed if completed else 0
                    print(
                        f"    [python] {completed}/{total} "
                        f"(acc={acc:.3f}) id={res['id']} "
                        f"hard={res.get('hard', '?')} soft={res.get('soft', 0):.2f}",
                        flush=True,
                    )
                    outf.write(json.dumps(res, ensure_ascii=False) + "\n")
                    outf.flush()

                timed_out = [
                    fut for fut in pending_futs
                    if now - started_at.get(str(futs[fut]["id"]), now) >= task_timeout
                ]
                for fut in timed_out:
                    pending_futs.discard(fut)
                    fut.cancel()
                    res = _timeout_result(futs[fut])
                    results.append(res)
                    completed += 1
                    outf.write(json.dumps(res, ensure_ascii=False) + "\n")
                    outf.flush()
        finally:
            ex.shutdown(wait=False, cancel_futures=True)

    return results
