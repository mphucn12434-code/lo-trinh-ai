"""Bộ khung soạn module (dùng từ K2 trở đi).

Mỗi module có một thư mục tools/authoring/<id>/ chứa các file khai báo bài học và một file build.py
gọi build(). build() ghi lời giải ra content/solutions/, chạy thử, rồi ghi content/modules/<id>.json.
Sau lần tạo đầu, file JSON và các file lời giải là nguồn chính.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import run_solutions  # noqa: E402

OPENED = "21/12/2026"


def fr(title, url, part, why, verified=True):
    return {"title": title, "url": url, "part": part, "why": why, "verified": verified}


def src(title, provider, url, part, note="", language="English", requires_account=False, verified=True, youtube_id=None):
    """youtube_id: mã video YouTube mà trang nguồn nhúng (đọc từ chính trang nguồn), để trang bài học nhúng lại."""
    out = {"title": title, "provider": provider, "url": url}
    if youtube_id:
        out["youtube_id"] = youtube_id
    out.update({"part": part, "language": language, "requires_account": requires_account, "verified": verified, "note": note})
    return out


def ex(level, kind, prompt, hint, solution, rubric, code=None, lang="py", stdin=None, expected=None):
    """code=None: bài lý thuyết hoặc tính toán không có file chạy (đáp án đã kiểm bằng cách khác)."""
    return {"level": level, "type": kind, "prompt": prompt, "hint": hint, "solution": solution,
            "rubric": rubric, "code": code, "lang": lang, "stdin": stdin, "expected": expected}


def lesson(mid, n, title, hours, objective, key_points, primary, further, src_ex, exercises, self_check, prereq=None):
    lid = f"{mid}-B{n:02d}"
    return {
        "id": lid, "order": n, "title": title, "hours": hours, "objective": objective,
        "key_points": key_points, "primary_source": primary, "further_reading": further,
        "source_exercises": [{"title": t, "url": u, "part": p} for t, u, p in src_ex],
        "exercises": exercises, "self_check": self_check,
        "prerequisite_lessons": prereq if prereq is not None else ([f"{mid}-B{n-1:02d}"] if n > 1 else []),
    }


def build(module, lessons):
    mid = module["id"]
    sol_root = ROOT / "content" / "solutions"
    out_lessons, bad = [], 0
    for les in lessons:
        folder = sol_root / les["id"]
        exs = []
        for i, e in enumerate(les["exercises"], 1):
            item = {"id": f"{les['id']}-E{i}", "level": e["level"], "type": e["type"], "prompt": e["prompt"],
                    "hint": e["hint"], "solution": e["solution"], "solution_file": "", "rubric": e["rubric"], "tested": False}
            if e["code"] is not None:
                folder.mkdir(parents=True, exist_ok=True)
                path = folder / f"e{i}.{e['lang']}"
                path.write_text(e["code"].lstrip("\n"), encoding="utf-8")
                for suffix, key in ((".stdin.txt", "stdin"), (".expected.txt", "expected")):
                    side = folder / f"e{i}{suffix}"
                    if e[key] is not None:
                        side.write_text(e[key], encoding="utf-8")
                    elif side.exists():
                        side.unlink()
                ok, detail = run_solutions.run_one(path)
                if not ok:
                    bad += 1
                    print(f"LỖI {item['id']}: {detail}")
                item["solution_file"] = str(path.relative_to(ROOT)).replace("\\", "/")
                item["tested"] = bool(ok)
            exs.append(item)
        out = dict(les)
        out["exercises"] = exs
        out_lessons.append(out)
    data = dict(module)
    data["lessons"] = out_lessons
    target = ROOT / "content" / "modules" / f"{mid}.json"
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n_ex = sum(len(x["exercises"]) for x in out_lessons)
    n_file = sum(1 for x in out_lessons for e in x["exercises"] if e["solution_file"])
    n_ok = sum(1 for x in out_lessons for e in x["exercises"] if e["tested"])
    hours = sum(x["hours"] for x in out_lessons)
    print(f"{mid}: {len(out_lessons)} bài, {hours} giờ, {n_ex} bài tập, {n_ok}/{n_file} lời giải có file chạy đúng -> {target.relative_to(ROOT)}")
    return bad == 0
