"""Kiểm tra content/modules/*.json theo định dạng trong CLAUDE.md và các ràng buộc của đề.

Dùng: python3 tools/validate.py
Thoát mã 0 khi không có lỗi.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = {"nhan_biet", "van_dung", "mo_rong"}
TYPES = {"code", "tinh_toan", "ly_thuyet"}

MODULE_KEYS = {"id": str, "type": str, "title": str, "order": int, "months": str, "hours": (int, float),
               "prerequisites": list, "for_contests": list, "goal": str, "final_project": str,
               "project_rubric": list, "pass_criteria": list, "quiz": list, "lessons": list}
LESSON_KEYS = {"id": str, "order": int, "title": str, "hours": (int, float), "objective": str,
               "key_points": list, "primary_source": dict, "further_reading": list,
               "source_exercises": list, "exercises": list, "self_check": list, "prerequisite_lessons": list}
SOURCE_KEYS = {"title": str, "provider": str, "url": str, "part": str, "language": str,
               "requires_account": bool, "verified": bool, "note": str}
FURTHER_KEYS = {"title": str, "url": str, "part": str, "why": str, "verified": bool}
EXERCISE_KEYS = {"id": str, "level": str, "type": str, "prompt": str, "hint": str, "solution": str,
                 "solution_file": str, "rubric": str, "tested": bool}


# Khoá tuỳ chọn, thêm theo yêu cầu ngày 21/12/2026: mã video YouTube của bài giảng để nhúng vào trang bài học.
SRC_EX_KEYS = {"title": str, "url": str, "part": str}
OPTIONAL_KEYS = {id(SOURCE_KEYS): ("youtube_id",), id(SRC_EX_KEYS): ("picks",)}


def check_keys(obj, spec, where, errors):
    for key, typ in spec.items():
        if key not in obj:
            errors.append(f"{where}: thiếu khoá {key}")
        elif not isinstance(obj[key], typ) or (typ is int and isinstance(obj[key], bool)):
            errors.append(f"{where}: khoá {key} sai kiểu")
    for key in obj:
        if key not in spec and key not in OPTIONAL_KEYS.get(id(spec), ()):
            errors.append(f"{where}: khoá lạ {key}")


def validate_module(path, errors, warnings):
    data = json.loads(path.read_text(encoding="utf-8"))
    mid = data.get("id", path.stem)
    check_keys(data, MODULE_KEYS, mid, errors)
    if data.get("type") not in ("core", "branch"):
        errors.append(f"{mid}: type phải là core hoặc branch")
    if len(data.get("quiz", [])) != 10:
        errors.append(f"{mid}: quiz phải có đúng 10 câu")
    for i, q in enumerate(data.get("quiz", []), 1):
        check_keys(q, {"question": str, "choices": list, "answer": str, "explanation": str}, f"{mid} quiz {i}", errors)
        if q.get("answer") not in q.get("choices", []):
            errors.append(f"{mid} quiz {i}: answer không nằm trong choices")
    if not data.get("project_rubric"):
        errors.append(f"{mid}: thiếu project_rubric")
    lessons = data.get("lessons", [])
    total = sum(x.get("hours", 0) for x in lessons)
    if abs(total - data.get("hours", 0)) > 0.1 * data.get("hours", 0):
        errors.append(f"{mid}: tổng giờ các bài {total} lệch quá 10% so với {data.get('hours')}")
    seen = set()
    for n, les in enumerate(lessons, 1):
        lid = les.get("id", f"{mid}-?{n}")
        check_keys(les, LESSON_KEYS, lid, errors)
        if les.get("order") != n:
            errors.append(f"{lid}: order phải là {n}")
        if not 2 <= les.get("hours", 0) <= 5:
            errors.append(f"{lid}: số giờ phải từ 2 đến 5")
        kp = les.get("key_points", [])
        if not 3 <= len(kp) <= 6:
            errors.append(f"{lid}: cần 3 đến 6 key_points")
        for k in kp:
            if len(k.split()) > 15:
                errors.append(f"{lid}: key_point dài hơn 15 từ: {k}")
        check_keys(les.get("primary_source", {}), SOURCE_KEYS, f"{lid} primary_source", errors)
        yt = les.get("primary_source", {}).get("youtube_id")
        if yt is not None and not re.fullmatch(r"[\w-]{11}", str(yt)):
            errors.append(f"{lid}: youtube_id không đúng dạng 11 ký tự")
        fr = les.get("further_reading", [])
        if not 1 <= len(fr) <= 2:
            errors.append(f"{lid}: cần 1 đến 2 further_reading")
        for f in fr:
            check_keys(f, FURTHER_KEYS, f"{lid} further_reading", errors)
            if not f.get("verified"):
                warnings.append(f"{lid}: further_reading chưa xác minh: {f.get('url')}")
        if not les.get("primary_source", {}).get("verified"):
            warnings.append(f"{lid}: primary_source chưa xác minh")
        for s in les.get("source_exercises", []):
            check_keys(s, SRC_EX_KEYS, f"{lid} source_exercises", errors)
            # picks: 3-4 bài chọn lọc từ nguồn, tóm tắt bằng lời của người soạn (không chép đề), hiện thẳng trên trang.
            picks = s.get("picks")
            if picks is not None:
                if not isinstance(picks, list) or not (1 <= len(picks) <= 5):
                    errors.append(f"{lid} source_exercises: picks phải là danh sách 1 đến 5 mục")
                else:
                    for pk in picks:
                        check_keys(pk, {"label": str, "task": str}, f"{lid} picks", errors)
                        if len(pk.get("task", "")) < 20:
                            errors.append(f"{lid} picks: mô tả quá ngắn: {pk.get('label')}")
        exs = les.get("exercises", [])
        if not 3 <= len(exs) <= 5:
            errors.append(f"{lid}: cần 3 đến 5 bài tập tự soạn")
        if {e.get("level") for e in exs} != LEVELS:
            errors.append(f"{lid}: bài tập phải đủ ba mức")
        for e in exs:
            eid = e.get("id", lid + "-E?")
            check_keys(e, EXERCISE_KEYS, eid, errors)
            if e.get("level") not in LEVELS or e.get("type") not in TYPES:
                errors.append(f"{eid}: level hoặc type không hợp lệ")
            if e.get("solution_file") and not (ROOT / e["solution_file"]).exists():
                errors.append(f"{eid}: không thấy file {e['solution_file']}")
            if e.get("type") == "code" and not e.get("solution_file"):
                errors.append(f"{eid}: bài lập trình phải có solution_file")
            if e.get("solution_file") and not e.get("tested"):
                warnings.append(f"{eid}: lời giải chưa chạy đúng")
        for p in les.get("prerequisite_lessons", []):
            if p not in seen:
                errors.append(f"{lid}: bài tiên quyết {p} không đứng trước")
        seen.add(lid)
    return data


def validate_extras(index, errors, warnings):
    """contests.json (cuộc thi) và guide.json (hướng dẫn học): hai file dữ liệu phụ của website."""
    cpath = ROOT / "content" / "contests.json"
    if cpath.exists() and index:
        data = json.loads(cpath.read_text(encoding="utf-8"))
        kinds = {m["id"]: m["type"] for m in index["modules"]}
        groups = {g["id"] for g in data["groups"]}
        seen = set()
        for c in data["contests"]:
            cid = c.get("id", "?")
            for key in ("id", "title", "group", "level", "team", "seasons", "earliest", "core", "core_note", "branches", "deeper", "facts", "channels"):
                if key not in c:
                    errors.append(f"contests.json: {cid} thiếu trường {key}")
            if cid in seen:
                errors.append(f"contests.json: trùng id {cid}")
            seen.add(cid)
            if c.get("group") not in groups:
                errors.append(f"contests.json: {cid} có nhóm lạ {c.get('group')}")
            for mid in c.get("core") or []:
                if kinds.get(mid) != "core":
                    errors.append(f"contests.json: {cid} ghi khối lõi lạ {mid}")
            for mid in c.get("branches", []):
                if kinds.get(mid) != "branch":
                    errors.append(f"contests.json: {cid} ghi nhánh lạ {mid}")
            for f in c.get("facts", []):
                if f.get("src") not in ("trang", "khao_sat"):
                    errors.append(f"contests.json: {cid} có dữ kiện thiếu nguồn")
            for ch in c.get("channels", []):
                if not str(ch.get("url", "")).startswith("http"):
                    errors.append(f"contests.json: {cid} có kênh thiếu url")
                if not ch.get("verified"):
                    if not ch.get("note"):
                        errors.append(f"contests.json: {cid} có kênh verified=false nhưng thiếu note")
                    warnings.append(f"contests.json: {cid}: link chưa xác minh {ch.get('url')}")
        cores = {m["id"] for m in index["modules"] if m["type"] == "core"}
        covered = {x["module"] for x in data.get("core_coverage", [])}
        if cores - covered:
            errors.append(f"contests.json: core_coverage thiếu {sorted(cores - covered)}")
    gpath = ROOT / "content" / "guide.json"
    if gpath.exists():
        guide = json.loads(gpath.read_text(encoding="utf-8"))
        ids = [s.get("id") for s in guide.get("sections", [])]
        if len(ids) != len(set(ids)) or not all(ids):
            errors.append("guide.json: id mục trống hoặc trùng")
        for s in guide.get("sections", []):
            if not s.get("title") or not s.get("blocks"):
                errors.append(f"guide.json: mục {s.get('id')} thiếu title hoặc blocks")
            for b in s.get("blocks", []):
                if not (set(b) & {"p", "steps", "points", "widget", "links"}):
                    errors.append(f"guide.json: mục {s.get('id')} có khối lạ {list(b)}")


def main():
    errors, warnings = [], []
    modules = {}
    for path in sorted((ROOT / "content" / "modules").glob("*.json")):
        try:
            modules[path.stem] = validate_module(path, errors, warnings)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: JSON không hợp lệ: {exc}")
    index_path = ROOT / "content" / "index.json"
    if index_path.exists():
        index = json.loads(index_path.read_text(encoding="utf-8"))
        ids = [m["id"] for m in index["modules"]]
        if len(ids) != len(set(ids)):
            errors.append("index.json: trùng id module")
        for m in index["modules"]:
            if m["id"] in modules:
                want = [(x["id"], x["title"], x["hours"], x["order"]) for x in modules[m["id"]]["lessons"]]
                got = [(x["id"], x["title"], x["hours"], x["order"]) for x in m["lessons"]]
                if want != got:
                    errors.append(f"index.json: danh sách bài của {m['id']} lệch với file module; chạy lại tools/build_index.py")
            for p in m.get("prerequisites", []):
                if p not in ids:
                    errors.append(f"index.json: {m['id']} có prerequisite lạ {p}")
    else:
        errors.append("thiếu content/index.json")
    validate_extras(index if index_path.exists() else None, errors, warnings)
    for w in warnings:
        print("CẢNH BÁO", w)
    for e in errors:
        print("LỖI", e)
    print(f"{len(modules)} module, {len(errors)} lỗi, {len(warnings)} cảnh báo")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
