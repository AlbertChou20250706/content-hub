#!/usr/bin/env python3
"""trending-tech cross-day ranking step (runs before the claude -p write-up step).

Reads the rolling window written by collect.py and picks the top 2 items
*overall* using cross-day weighting, not a single day's snapshot:

    final_score = (sum of that item's normalized score on every day it
                   appeared) * (1 + 0.2 * (appearance_count - 1))

This rewards an item that keeps showing up across several days (sustained
interest) over one that only spiked once on a single day, which is the
point of running collect.py daily but only curating twice a week.

Items that have already been curated in a previous run (i.e. already have
a trending-tech/<date>_<slug>/source.md written for them, merged or not)
are excluded before picking the top N. Without this, an item that stays
"hot" across the whole 7-day rolling window keeps winning every single
Mon/Fri curation run, since nothing else remembered it had already been
proposed — this is exactly what produced duplicate candidate PRs
(2026-12-18 and 2026-12-21 both surfacing the same two items). See
already_curated_keys() below for how a "previously curated" item is
recognized.

This script does NOT make the final pick of exactly 2 items to write up —
that used to happen here mechanically (just slice the top 2 by score), but
pure trending-score ranking skews heavily toward whatever a Hacker
News/GitHub-developer audience finds exciting (e.g. a dependently-typed
formal-verification language), which is often far too niche/specialized
for content-hub's actual audience. So this script writes a wider POOL_SIZE
candidate pool (see POOL_SIZE below), and PROMPT_curate.md's write-up step
is responsible for picking the 2 most *accessible to a general audience*
out of that pool — still "genuinely trending" (bounded by this pool), but
not just "whatever scored highest" (2026-12-21 change).

Run with: python3 rank.py
Writes: _state/top_picks_<today>.json (consumed by PROMPT_curate.md / claude -p)
No network access, no secrets — arithmetic over the already-collected
_state/daily_snapshots.json plus a scan of trending-tech/*/source.md files, both
in the working tree and on every fetched branch / pull request head (2027-01-02:
proposals that were never merged kept coming back).
"""
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parent
TRENDING_TECH_DIR = PIPELINE_DIR.parent
STATE_PATH = PIPELINE_DIR / "_state" / "daily_snapshots.json"
SOURCES_PATH = PIPELINE_DIR / "sources.json"

SUSTAINED_BONUS_PER_EXTRA_DAY = 0.2
# How many of the top-ranked (not-yet-curated) items to hand to the write-up
# step as candidates. The write-up step (PROMPT_curate.md) then picks
# WRITE_UP_COUNT of these based on general-audience accessibility, not just
# takes the top-scoring ones — see the module docstring.
POOL_SIZE = 16
WRITE_UP_COUNT = 2
# Pool slots kept for a source whose items stay on its list for a day or two
# and so can never out-score a Hacker News thread seen several days in a row.
RESERVED_POOL_SLOTS = {"bnext": 8, "hackernews": 3}

SOURCE_ID_RE = re.compile(r"<!--\s*trending-tech-source-id:\s*(\S+)\s*-->")
SOURCE_URL_RE = re.compile(r"^>\s*來源：.*｜(\S+)\s*$", re.MULTILINE)
TITLE_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
BNEXT_ARTICLE_RE = re.compile(r"bnext\.com\.tw/article/(\d+)")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def normalize_url(url):
    return url.strip().rstrip("/").lower()


def proposed_texts_from_git(repo_dir):
    """Every trending-tech/*/source.md on any fetched remote branch or pull
    request head, so a proposal that was closed or is still open counts as
    already proposed too. The workflow fetches refs/pull/*/head first."""
    def git(*args):
        return subprocess.run(["git", "-C", str(repo_dir), *args], check=True, capture_output=True,
                              text=True, encoding="utf-8").stdout

    blobs = set()
    try:
        refs = git("for-each-ref", "--format=%(refname)", "refs/remotes").split()
        for ref in refs:
            for line in git("ls-tree", "-r", ref, "--", "trending-tech").splitlines():
                meta, _, path = line.partition("\t")
                if re.fullmatch(r"trending-tech/[^/]+/source\.md", path):
                    blobs.add(meta.split()[2])
        return [git("cat-file", "blob", blob) for blob in sorted(blobs)]
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"WARNING: could not read past proposals from git: {exc}", file=sys.stderr)
        return []


def already_curated_keys(trending_tech_dir):
    """Scan every existing trending-tech/<date>_<slug>/source.md (skipping the
    _pipeline/ folder itself) and collect the ids and urls of items already
    written up, so rank() can exclude them regardless of whether the PR that
    proposed them was ever merged.

    Matches on an explicit `<!-- trending-tech-source-id: ID -->` marker when
    present (added going forward by PROMPT_curate.md), and always also on the
    URL in the `> 來源：...｜<url>` header line, so candidates written before
    the marker existed are still recognized. Proposals that only exist on a
    branch or a pull request are read from git (proposed_texts_from_git).
    """
    texts = [p.read_text(encoding="utf-8") for p in sorted(trending_tech_dir.glob("*/source.md"))]
    texts += proposed_texts_from_git(trending_tech_dir.parent)
    ids, urls, titles = set(), set(), set()
    for text in texts:
        ids.update(SOURCE_ID_RE.findall(text))
        ids.update(f"bnext_{n}" for n in BNEXT_ARTICLE_RE.findall(text))
        urls.update(normalize_url(u) for u in SOURCE_URL_RE.findall(text))
        titles.update(TITLE_RE.findall(text)[:1])
    return ids, urls, titles


def enabled_sources(cfg):
    names = {name for name in ("hackernews", "github_trending", "bnext") if cfg.get(name, {}).get("enabled")}
    if cfg["rss"]["enabled"]:
        names |= {f"rss:{feed['name']}" for feed in cfg["rss"]["feeds"]}
    return names


def build_pool(ranked):
    """Top POOL_SIZE by score, after keeping RESERVED_POOL_SLOTS per source."""
    kept = {e["id"] for source, n in RESERVED_POOL_SLOTS.items()
            for e in [e for e in ranked if e["source"] == source][:n]}
    for entry in ranked:
        if len(kept) >= POOL_SIZE:
            break
        kept.add(entry["id"])
    return [e for e in ranked if e["id"] in kept]


def rank(snapshots, excluded_ids=frozenset(), excluded_urls=frozenset()):
    by_id = {}
    for snap in snapshots:
        for item in snap["items"]:
            entry = by_id.setdefault(
                item["id"],
                {
                    "id": item["id"],
                    "title": item["title"],
                    "url": item["url"],
                    "source": item["source"],
                    "extra": item.get("extra", {}),
                    "appearances": [],
                },
            )
            entry["appearances"].append({"date": snap["date"], "score": item["score"], "raw_score": item["raw_score"]})

    ranked = []
    excluded = []
    for entry in by_id.values():
        if entry["id"] in excluded_ids or normalize_url(entry["url"]) in excluded_urls:
            excluded.append(entry)
            continue
        appearance_count = len(entry["appearances"])
        score_sum = sum(a["score"] for a in entry["appearances"])
        final_score = score_sum * (1 + SUSTAINED_BONUS_PER_EXTRA_DAY * (appearance_count - 1))
        ranked.append(
            {
                **entry,
                "appearance_count": appearance_count,
                "score_sum": round(score_sum, 2),
                "final_score": round(final_score, 2),
            }
        )

    ranked.sort(key=lambda e: e["final_score"], reverse=True)
    return ranked, excluded


def main():
    state = load_json(STATE_PATH)
    snapshots = state["snapshots"]
    if not snapshots:
        print("No snapshots in the window yet — nothing to rank. "
              "collect.py needs to have run at least once first.", file=sys.stderr)
        sys.exit(1)

    # A source removed from sources.json stays in the 7-day window for a while; drop it here.
    enabled = enabled_sources(load_json(SOURCES_PATH))
    snapshots = [{**s, "items": [i for i in s["items"] if i["source"] in enabled]} for s in snapshots]

    excluded_ids, excluded_urls, proposed_titles = already_curated_keys(TRENDING_TECH_DIR)
    ranked, excluded = rank(snapshots, excluded_ids, excluded_urls)
    pool = build_pool(ranked)

    if excluded:
        print(f"Skipped {len(excluded)} already-curated item(s) (source.md already exists for them):",
              file=sys.stderr)
        for entry in excluded:
            print(f"  [{entry['source']}] {entry['title']}", file=sys.stderr)

    today = datetime.now(timezone.utc).astimezone().date().isoformat()
    out_path = PIPELINE_DIR / "_state" / f"top_picks_{today}.json"
    save_json(
        out_path,
        {
            "generated_at": today,
            "window": {"from": snapshots[0]["date"], "to": snapshots[-1]["date"], "days": len(snapshots)},
            "candidates_considered": len(ranked),
            "already_curated_excluded": len(excluded),
            "write_up_count": WRITE_UP_COUNT,
            "already_proposed_titles": sorted(proposed_titles),
            "top_picks": pool,
        },
    )

    print(f"Ranked {len(ranked)} distinct items across {len(snapshots)} day(s) "
          f"({snapshots[0]['date']} .. {snapshots[-1]['date']}), "
          f"{len(excluded)} excluded as already-curated.")
    if not pool:
        print("No new (not-already-curated) candidates this run — nothing to write up. "
              "This is expected if everything still in the 7-day window has already "
              "been proposed before; PROMPT_curate.md should skip opening a PR.")
    print(f"Pool of {len(pool)} (top {POOL_SIZE} by score) written to "
          f"{out_path.relative_to(PIPELINE_DIR.parent.parent)} for the write-up step to pick "
          f"{WRITE_UP_COUNT} accessible ones from:")
    for pick in pool:
        print(f"  [{pick['source']}] {pick['title']} — final_score={pick['final_score']} "
              f"(seen {pick['appearance_count']}/{len(snapshots)} days)")


if __name__ == "__main__":
    main()
