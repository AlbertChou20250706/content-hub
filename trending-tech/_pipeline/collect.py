#!/usr/bin/env python3
"""trending-tech daily collection step.

Fetches today's trending signal from three free, no-key sources (Hacker News,
GitHub Trending, a couple of RSS feeds), scores each item on a 0-100 scale
within its own source, and appends one snapshot to the rolling window in
_state/daily_snapshots.json. This step does NOT pick "the best" items — it
only records raw signal. The Monday/Friday curation step (rank.py +
PROMPT_curate.md) does the actual cross-day ranking and write-up.

Run with: python3 collect.py
Needs: requests, beautifulsoup4 (installed by the workflow, not vendored here).
No API keys / secrets required — every source here is public and free.

A single source failing (network hiccup, GitHub changed its markup, ...)
must never crash the whole run: each source is wrapped in try/except and
simply contributes zero items if it fails, so the other sources still get
recorded for the day.
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests
from bs4 import BeautifulSoup

PIPELINE_DIR = Path(__file__).resolve().parent
SOURCES_PATH = PIPELINE_DIR / "sources.json"
STATE_PATH = PIPELINE_DIR / "_state" / "daily_snapshots.json"

USER_AGENT = "content-hub-trending-tech-collector/1.0 (+https://github.com/AlbertChou20250706/content-hub)"
TIMEOUT = 15


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def normalize_scores(items):
    """Min-max normalize the 'raw_score' field of a list of item dicts to 0-100."""
    if not items:
        return items
    raw_scores = [it["raw_score"] for it in items]
    lo, hi = min(raw_scores), max(raw_scores)
    for it in items:
        if hi == lo:
            it["score"] = 100.0
        else:
            it["score"] = round((it["raw_score"] - lo) / (hi - lo) * 100, 2)
    return items


def collect_hackernews(cfg):
    items = []
    try:
        top_ids = requests.get(cfg["top_stories_url"], timeout=TIMEOUT).json()
        top_ids = top_ids[: cfg["fetch_top_n_ids"]]
        fetched = []
        for story_id in top_ids:
            try:
                item = requests.get(
                    cfg["item_url_template"].format(id=story_id), timeout=TIMEOUT
                ).json()
            except Exception as exc:  # noqa: BLE001 - one bad item must not stop the batch
                print(f"[hackernews] skip id={story_id}: {exc}", file=sys.stderr)
                continue
            if not item or item.get("type") != "story" or not item.get("title"):
                continue
            fetched.append(
                {
                    "source": "hackernews",
                    "id": f"hn_{item['id']}",
                    "title": item["title"],
                    "url": item.get("url") or f"https://news.ycombinator.com/item?id={item['id']}",
                    "raw_score": item.get("score", 0),
                    "extra": {"comments": item.get("descendants", 0)},
                }
            )
        fetched.sort(key=lambda it: it["raw_score"], reverse=True)
        items = normalize_scores(fetched[: cfg["keep_top_n"]])
    except Exception as exc:  # noqa: BLE001 - a whole-source failure must not crash collect.py
        print(f"[hackernews] source failed: {exc}", file=sys.stderr)
    return items


def collect_github_trending(cfg):
    items = []
    try:
        resp = requests.get(cfg["url"], timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        fetched = []
        for row in soup.select("article.Box-row"):
            link = row.select_one("h2 a")
            if not link or not link.get("href"):
                continue
            full_name = link["href"].strip("/")
            desc_tag = row.select_one("p")
            description = desc_tag.get_text(strip=True) if desc_tag else ""
            stars_today = 0
            match = re.search(r"([\d,]+)\s+stars?\s+today", row.get_text(" "))
            if match:
                stars_today = int(match.group(1).replace(",", ""))
            fetched.append(
                {
                    "source": "github_trending",
                    "id": f"gh_{full_name}",
                    "title": full_name,
                    "url": f"https://github.com/{full_name}",
                    "raw_score": stars_today,
                    "extra": {"description": description},
                }
            )
        fetched.sort(key=lambda it: it["raw_score"], reverse=True)
        items = normalize_scores(fetched[: cfg["keep_top_n"]])
        if not items:
            print("[github_trending] parsed 0 repos — GitHub likely changed its markup", file=sys.stderr)
    except Exception as exc:  # noqa: BLE001
        print(f"[github_trending] source failed: {exc}", file=sys.stderr)
    return items


def collect_rss(cfg):
    import xml.etree.ElementTree as ET

    items = []
    for feed in cfg["feeds"]:
        try:
            resp = requests.get(feed["url"], timeout=TIMEOUT, headers={"User-Agent": USER_AGENT})
            resp.raise_for_status()
            root = ET.fromstring(resp.content)
            entries = root.findall(".//item")
            if not entries:
                entries = root.findall(".//{http://www.w3.org/2005/Atom}entry")
            fetched = []
            for rank, entry in enumerate(entries[: cfg["keep_top_n_per_feed"]]):
                title_el = entry.find("title")
                link_el = entry.find("link")
                title = (title_el.text or "").strip() if title_el is not None else ""
                if link_el is not None:
                    url = (link_el.text or link_el.get("href") or "").strip()
                else:
                    url = ""
                if not title or not url:
                    continue
                # RSS has no native popularity number; approximate with feed position
                # (earlier in the feed = more prominent = higher score).
                raw_score = cfg["keep_top_n_per_feed"] - rank
                fetched.append(
                    {
                        "source": f"rss:{feed['name']}",
                        "id": f"rss_{feed['name']}_{abs(hash(url))}",
                        "title": title,
                        "url": url,
                        "raw_score": raw_score,
                        "extra": {"feed_label": feed["label"], "category_hint": feed.get("category_hint", "")},
                    }
                )
            items.extend(normalize_scores(fetched))
        except Exception as exc:  # noqa: BLE001 - one feed failing must not drop the others
            print(f"[rss:{feed['name']}] source failed: {exc}", file=sys.stderr)
    return items


def main():
    sources = load_json(SOURCES_PATH)
    today = datetime.now(timezone.utc).astimezone().date().isoformat()

    all_items = []
    if sources["hackernews"]["enabled"]:
        all_items += collect_hackernews(sources["hackernews"])
    if sources["github_trending"]["enabled"]:
        all_items += collect_github_trending(sources["github_trending"])
    if sources["rss"]["enabled"]:
        all_items += collect_rss(sources["rss"])

    if not all_items:
        print("WARNING: every source failed today — writing an empty snapshot so the", file=sys.stderr)
        print("rolling window still advances, but nothing was actually collected.", file=sys.stderr)

    state = load_json(STATE_PATH)
    state["snapshots"] = [s for s in state["snapshots"] if s["date"] != today]
    state["snapshots"].append({"date": today, "items": all_items})
    state["snapshots"].sort(key=lambda s: s["date"])
    window_days = sources.get("window_days", 7)
    state["snapshots"] = state["snapshots"][-window_days:]

    save_json(STATE_PATH, state)
    print(f"Collected {len(all_items)} items for {today} "
          f"(hn={sum(1 for i in all_items if i['source']=='hackernews')}, "
          f"github={sum(1 for i in all_items if i['source']=='github_trending')}, "
          f"rss={sum(1 for i in all_items if i['source'].startswith('rss:'))}). "
          f"Window now holds {len(state['snapshots'])} day(s).")


if __name__ == "__main__":
    main()
