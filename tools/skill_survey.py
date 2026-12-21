"""Khảo sát repo GitHub chứa Agent Skill về thiết kế giao diện.

Bước 1 (search): chạy nhiều truy vấn search/repositories và search/code,
gom tập ứng viên, ghi research/skills-candidates.json.
Bước 2 (meta): lấy số liệu sống của từng repo được chỉ định.

Chỉ gọi GitHub REST API (đọc). Không cài, không chạy mã của repo nào.
"""
import json
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research"

REPO_QUERIES = [
    "claude skill design", "claude skills design", "agent skill design",
    "agent skills design", "design skill claude code", "frontend design skill",
    "ui ux skill", "ui skills agent", "ai slop design", "anti slop",
    "anti ai slop frontend", "taste skill", "typography skill",
    "motion animation skill agent", "ux writing skill", "microcopy skill",
    "design system skill claude", "SKILL.md design", "web design guidelines agent",
    "interface design claude", "design engineering skill", "claude code design plugin",
    "impeccable design", "hallmark design skill", "humanizer skill",
    "topic:claude-skills", "topic:agent-skills", "topic:claude-code-skills",
    "topic:claude-skill", "topic:agent-skill", "topic:skills design",
    "topic:ai-slop", "topic:design-skills", "color palette skill claude",
    "layout spacing skill agent", "ui design skill codex", "design taste agent",
    "awesome claude skills", "awesome agent skills", "awesome design skills",
]

CODE_QUERIES = [
    'filename:SKILL.md "AI slop"',
    "filename:SKILL.md typography spacing color layout",
    "filename:SKILL.md easing animation motion interface",
    "filename:SKILL.md microcopy",
    'filename:SKILL.md "generic AI" design',
    'filename:SKILL.md "anti-pattern" typography',
    "filename:SKILL.md OKLCH",
    'filename:SKILL.md "UX writing"',
]


def api(path, accept="application/vnd.github+json", retries=3):
    url = "https://api.github.com" + path
    for attempt in range(retries):
        p = subprocess.run(
            ["curl", "-sS", "-m", "40", "-H", f"Accept: {accept}",
             "-H", "X-GitHub-Api-Version: 2022-11-28", "-w", "\n%{http_code}", url],
            capture_output=True, text=True)
        body, _, code = p.stdout.rpartition("\n")
        if code == "200":
            return json.loads(body)
        if code in ("403", "429"):
            print("  rate-limited", code, path[:70], "attempt", attempt, flush=True)
            if retries == 1:
                return {"_error": code, "_body": body[:200]}
            time.sleep(35)
            continue
        return {"_error": code, "_body": body[:300]}
    return {"_error": "rate", "_body": ""}


def search():
    found = {}
    log = []
    for q in REPO_QUERIES:
        d = api("/search/repositories?q=" + urllib.parse.quote(q) + "&sort=stars&order=desc&per_page=50")
        items = d.get("items", [])
        log.append({"kind": "repo", "q": q, "total": d.get("total_count"), "got": len(items), "err": d.get("_error")})
        print(log[-1], flush=True)
        for it in items:
            r = found.setdefault(it["full_name"], {"via": []})
            r["via"].append(q)
            r.update(stars=it["stargazers_count"], description=it.get("description"),
                     topics=it.get("topics"), pushed_at=it.get("pushed_at"),
                     license=(it.get("license") or {}).get("spdx_id"), archived=it.get("archived"),
                     fork=it.get("fork"))
        time.sleep(2.2)
    for q in CODE_QUERIES:
        d = api("/search/code?q=" + urllib.parse.quote(q) + "&per_page=100")
        items = d.get("items", [])
        log.append({"kind": "code", "q": q, "total": d.get("total_count"), "got": len(items), "err": d.get("_error")})
        print(log[-1], flush=True)
        for it in items:
            r = found.setdefault(it["repository"]["full_name"], {"via": []})
            r["via"].append("code:" + q)
            r.setdefault("skill_paths", [])
            if it["path"] not in r["skill_paths"]:
                r["skill_paths"].append(it["path"])
        time.sleep(7)
    OUT.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (OUT / "skills-candidates.json").write_text(json.dumps(
        {"fetched_at_utc": stamp, "queries": log, "repos": found}, ensure_ascii=False, indent=1))
    print("saved after search phase", len(found), flush=True)
    # repo chỉ thấy qua code search chưa có số sao: tra 1 lần, không thử lại khi 403
    for name, r in found.items():
        if "stars" not in r:
            d = api("/repos/" + name, retries=1)
            if "_error" in d:
                r["stars"] = None
                continue
            r.update(stars=d["stargazers_count"], description=d.get("description"),
                     topics=d.get("topics"), pushed_at=d.get("pushed_at"),
                     license=(d.get("license") or {}).get("spdx_id"), archived=d.get("archived"),
                     fork=d.get("fork"))
    OUT.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (OUT / "skills-candidates.json").write_text(json.dumps(
        {"fetched_at_utc": stamp, "queries": log, "repos": found}, ensure_ascii=False, indent=1))
    print("fetched", stamp, "repos", len(found))


def meta(names):
    """Số liệu sống qua search API với bộ lọc repo: (endpoint /repos bị proxy của phiên chặn).

    last_commit lấy từ bản sao git (xem SKILLS.md), ở đây chỉ có pushed_at.
    """
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    res = {"fetched_at_utc": stamp, "source": "GET /search/repositories?q=repo:<owner>/<name>", "repos": {}}
    for k in range(0, len(names), 5):
        chunk = names[k:k + 5]
        q = " ".join("repo:" + n for n in chunk)
        d = api("/search/repositories?q=" + urllib.parse.quote(q) + "&per_page=20")
        got = {it["full_name"].lower(): it for it in d.get("items", [])}
        for n in chunk:
            it = got.get(n.lower())
            if not it:
                res["repos"][n] = {"_error": d.get("_error") or "không tìm thấy"}
                continue
            res["repos"][n] = {
                "full_name": it["full_name"], "html_url": it["html_url"], "stars": it["stargazers_count"],
                "default_branch": it.get("default_branch"),
                "license_spdx": (it.get("license") or {}).get("spdx_id"),
                "license_name": (it.get("license") or {}).get("name"),
                "pushed_at": it.get("pushed_at"), "archived": it.get("archived"), "fork": it.get("fork"),
                "description": it.get("description"), "topics": it.get("topics"),
            }
        print("chunk", k // 5, [ (n, res["repos"][n].get("stars")) for n in chunk ], flush=True)
        time.sleep(2.5)
    (OUT / "skills-meta.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "search":
        search()
    elif sys.argv[1] == "meta":
        meta(sys.argv[2:])
