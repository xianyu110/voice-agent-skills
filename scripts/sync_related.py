#!/usr/bin/env python3
"""每日检索 GitHub 同类仓库，自动更新仓库内的 related.json 与 README「同类仓库」区块。

仅使用 Python 标准库；配置见仓库根目录 related-queries.json。
用法：
    export GITHUB_TOKEN=...   # Actions 中自动提供
    python scripts/sync_related.py
    python scripts/sync_related.py --dry-run   # 只打印，不写文件
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(ROOT, "related-queries.json")
DATA_PATH = os.path.join(ROOT, "related.json")
README_PATH = os.path.join(ROOT, "README.md")

START = "<!-- RELATED:START -->"
END = "<!-- RELATED:END -->"

API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "xianyu110-related-repos-sync",
}
if TOKEN:
    HEADERS["Authorization"] = "Bearer " + TOKEN

DRY_RUN = "--dry-run" in sys.argv


def api_get(path: str, params: dict | None = None, retries: int = 3):
    """GET GitHub API，返回 (status, data)。限流或网络错误会退避重试。"""
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    delay = 15
    last_err = ""
    for attempt in range(retries):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:300]
            last_err = f"HTTP {e.code} {body}"
            if e.code == 404:
                return 404, None
            if e.code in (403, 429, 500, 502, 503, 504) and attempt < retries - 1:
                wait = delay if e.code in (403, 429) else 6
                print(f"  [retry {attempt + 1}/{retries}] {path}: {last_err[:120]} (sleep {wait}s)", flush=True)
                time.sleep(wait)
                delay *= 2
                continue
            return e.code, {"message": body}
        except Exception as e:  # noqa: BLE001
            last_err = repr(e)
            if attempt < retries - 1:
                print(f"  [retry {attempt + 1}/{retries}] {path}: {last_err[:120]}", flush=True)
                time.sleep(6)
                continue
    return 0, {"message": last_err}


def load_config() -> dict:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def normalize(item: dict) -> dict:
    return {
        "full_name": item["full_name"],
        "html_url": item.get("html_url") or ("https://github.com/" + item["full_name"]),
        "stars": int(item.get("stargazers_count") or 0),
        "language": item.get("language") or "",
        "description": (item.get("description") or "").strip(),
        "topics": item.get("topics") or [],
        "pushed_at": (item.get("pushed_at") or "")[:10],
    }


def haystack(repo: dict) -> str:
    return " ".join(
        [
            repo["full_name"],
            repo.get("description") or "",
            " ".join(repo.get("topics") or []),
        ]
    ).lower()


def relevant(repo: dict, cfg: dict) -> bool:
    if repo["full_name"].lower() == cfg["repo"].lower():
        return False
    owner = repo["full_name"].split("/")[0].lower()
    if owner in [o.lower() for o in (cfg.get("exclude_owners") or [])]:
        return False
    inc = [k.lower() for k in cfg.get("include_keywords") or []]
    exc = [k.lower() for k in cfg.get("exclude_keywords") or []]
    strong = [k.lower() for k in cfg.get("strong_keywords") or []]
    text = haystack(repo)
    if exc and any(k in text for k in exc):
        return False
    if strong:
        name_topics = (repo["full_name"] + " " + " ".join(repo.get("topics") or [])).lower()
        if not any(k in name_topics for k in strong):
            return False
    if inc and not any(k in text for k in inc):
        return False
    return True


def render_block(repos: list[dict], cfg: dict, updated: str) -> str:
    rows = cfg.get("readme_rows", 20)
    lines = [
        START,
        f"## 🔭 {cfg.get('section_title', '同类仓库')}（每日自动更新）",
        "",
        f"> 由 GitHub Actions 每天检索 GitHub 同类公开仓库（命中关键词：{', '.join(cfg.get('include_keywords', [])[:6]) or '相关主题'}），"
        f"按星标排序自动更新；最近更新：**{updated}**。完整 {len(repos)} 个仓库数据见 [`related.json`](related.json)。",
        "",
    ]
    if not repos:
        lines.append("_暂未检索到符合条件的仓库，可提交 Issue 推荐。_")
    else:
        lines.append("| 仓库 | 星标 | 语言 | 简介 |")
        lines.append("| --- | ---: | --- | --- |")
        for r in repos[:rows]:
            desc = " ".join((r.get("description") or "").split()).replace("|", "\\|")
            if len(desc) > 96:
                desc = desc[:95].rstrip() + "…"
            if not desc:
                desc = "—"
            lang = (r.get("language") or "—").replace("|", "\\|")
            lines.append(
                f"| [{r['full_name']}]({r['html_url']}) | {r['stars']:,} | {lang} | {desc} |"
            )
        if len(repos) > rows:
            lines.append("")
            lines.append(f"_表格仅展示前 {rows} 个，其余见 [`related.json`](related.json)。_")
    lines.append("")
    lines.append("> 收录规则：非 fork、未归档、未命中排除词；想新增或剔除仓库，欢迎通过 [Issue 表单](https://github.com/"
                 + cfg["repo"]
                 + "/issues/new?template=contact.yml) 反馈。")
    lines.append(END)
    return "\n".join(lines)


def update_readme(block: str) -> bool:
    with open(README_PATH, encoding="utf-8") as f:
        old = f.read()
    if START in old and END in old:
        pre = old.split(START, 1)[0]
        post = old.split(END, 1)[1]
        new = pre + block + post
    else:
        new = old.rstrip("\n") + "\n\n---\n\n" + block + "\n"
    if new == old:
        return False
    if not DRY_RUN:
        with open(README_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
    return True


def main() -> int:
    cfg = load_config()
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=int(cfg.get("max_age_days", 365)))
    min_stars = int(cfg.get("min_stars", 10))
    per_query = int(cfg.get("per_query", 15))
    max_results = int(cfg.get("max_results", 30))
    delay = float(cfg.get("search_delay_seconds", 2.0))

    pool: dict[str, dict] = {}
    errors = 0
    queries = cfg.get("queries") or []

    seeds = cfg.get("seeds") or []
    for full in seeds:
        code, data = api_get(f"/repos/{full}")
        if code == 200 and data:
            r = normalize(data)
            r["stars"] = int(data.get("stargazers_count") or 0)
            pool[r["full_name"]] = r
            print(f"[seed] {r['full_name']} ★{r['stars']:,}", flush=True)
        else:
            print(f"[seed] skip {full} ({code})", flush=True)

    for i, q in enumerate(queries):
        code, data = api_get(
            "/search/repositories",
            {"q": q, "sort": "stars", "order": "desc", "per_page": per_query},
        )
        if code == 200 and isinstance(data, dict):
            items = data.get("items") or []
            kept = 0
            for it in items:
                r = normalize(it)
                full = r["full_name"]
                if full in pool:
                    continue
                if it.get("fork") or it.get("archived"):
                    continue
                if r["stars"] < min_stars:
                    continue
                if r["pushed_at"]:
                    try:
                        pushed = datetime.strptime(r["pushed_at"], "%Y-%m-%d").replace(tzinfo=timezone.utc)
                        if pushed < cutoff:
                            continue
                    except ValueError:
                        pass
                if not relevant(r, cfg):
                    continue
                pool[full] = r
                kept += 1
            print(f"[query] {q!r} -> {len(items)} hits, +{kept} new", flush=True)
        else:
            errors += 1
            print(f"[query] {q!r} FAILED ({code}) {str(data)[:160]}", flush=True)
        if i < len(queries) - 1:
            time.sleep(delay)

    if errors and errors == len(queries):
        print("[error] 所有检索语句均失败，保留现有数据", flush=True)
        return 1

    repos = sorted(pool.values(), key=lambda r: (-r["stars"], r["full_name"].lower()))[:max_results]
    updated = now.strftime("%Y-%m-%d")
    payload = {
        "repo": cfg["repo"],
        "updated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "count": len(repos),
        "total_stars": sum(r["stars"] for r in repos),
        "repos": repos,
    }
    block = render_block(repos, cfg, updated)
    readme_changed = update_readme(block)
    if not DRY_RUN:
        with open(DATA_PATH, "w", encoding="utf-8", newline="\n") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print(
        f"[done] {cfg['repo']}: {len(repos)} repos, ★{payload['total_stars']:,}, "
        f"readme_changed={readme_changed}, dry_run={DRY_RUN}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
