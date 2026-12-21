"""Ghi lời giải K1 ra content/solutions/, chạy thử, rồi ghi content/modules/K1.json.

Dùng: python3 tools/authoring/K1/build.py
"""
import importlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))

from kit import ROOT  # noqa: E402
import run_solutions  # noqa: E402  (tools/run_solutions.py)

PARTS = ["part1", "part2", "part3", "part4"]


def main():
    lessons = []
    for name in PARTS:
        if not (HERE / f"{name}.py").exists():
            print("bỏ qua", name, "(chưa có)")
            continue
        lessons += importlib.import_module(name).LESSONS
    module = importlib.import_module("module_meta").MODULE if (HERE / "module_meta.py").exists() else {}

    sol_root = ROOT / "content" / "solutions"
    out_lessons = []
    for les in lessons:
        folder = sol_root / les["id"]
        folder.mkdir(parents=True, exist_ok=True)
        exs = []
        for i, e in enumerate(les["exercises"], 1):
            py = folder / f"e{i}.py"
            py.write_text(e["code"], encoding="utf-8")
            for suffix, key in ((".stdin.txt", "stdin"), (".expected.txt", "expected")):
                side = folder / f"e{i}{suffix}"
                if e[key] is not None:
                    side.write_text(e[key], encoding="utf-8")
                elif side.exists():
                    side.unlink()
            ok, detail = run_solutions.run_one(py)
            if not ok:
                print(f"LỖI {les['id']}-E{i}: {detail}")
            exs.append({
                "id": f"{les['id']}-E{i}", "level": e["level"], "type": e["type"],
                "prompt": e["prompt"], "hint": e["hint"], "solution": e["solution"],
                "solution_file": str(py.relative_to(ROOT)).replace("\\", "/"),
                "rubric": e["rubric"], "tested": bool(ok),
            })
        out = dict(les)
        out["exercises"] = exs
        out_lessons.append(out)

    module = dict(module)
    module["lessons"] = out_lessons
    target = ROOT / "content" / "modules" / "K1.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(module, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n_ex = sum(len(x["exercises"]) for x in out_lessons)
    n_ok = sum(1 for x in out_lessons for e in x["exercises"] if e["tested"])
    hours = sum(x["hours"] for x in out_lessons)
    print(f"{len(out_lessons)} bài, {hours} giờ, {n_ok}/{n_ex} lời giải chạy đúng -> {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
