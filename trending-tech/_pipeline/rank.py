#!/usr/bin/env python3
"""trending-tech cross-day ranking step (runs before the claude -p write-up step).

Reads the rolling window written by collect.py and picks the top 2 items
*overall* using cross-day weighting, not a single day's snapshot:

    final_score = (sum of that item's normalized score on every day it
                   appeared) * (1 + 0.2 * (appearance_count - 1))

This rewards an item that keeps showing up across several days (sustained
interest) over one that only spiked once on a single day, which is the
point of running collect.py daily but only curating twice a week.

Run with: python3 rank.py
Writes: _state/top_picks_<today>.json (consumed by PROMPT_curate.md / claude -p)
No network access, no secrets — pure arithmetic over the already-collected
_state/daily_snapshots.json.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parent
STATE_PATH = PIPELINE_DIR / "_state" / "daily_snapshots.json"

SUSTAINED_BONUS_PER_EXTRA_DAY = 0.2
TOP_N = 2


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def rank(snapshots):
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
    for entry in by_id.values():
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
    return ranked


def main():
    state = load_json(STATE_PATH)
    snapshots = state["snapshots"]
    if not snapshots:
        print("No snapshots in the window yet — nothing to rank. "
              "collect.py needs to have run at least once first.", file=sys.stderr)
        sys.exit(1)

    ranked = rank(snapshots)
    top = ranked[:TOP_N]

    today = datetime.now(timezone.utc).astimezone().date().isoformat()
    out_path = PIPELINE_DIR / "_state" / f"top_picks_{today}.json"
    save_json(
        out_path,
        {
            "generated_at": today,
            "window": {"from": snapshots[0]["date"], "to": snapshots[-1]["date"], "days": len(snapshots)},
            "candidates_considered": len(ranked),
            "top_picks": top,
        },
    )

    print(f"Ranked {len(ranked)} distinct items across {len(snapshots)} day(s) "
          f"({snapshots[0]['date']} .. {snapshots[-1]['date']}).")
    print(f"Top {TOP_N} written to {out_path.relative_to(PIPELINE_DIR.parent.parent)}:")
    for pick in top:
        print(f"  [{pick['source']}] {pick['title']} — final_score={pick['final_score']} "
              f"(seen {pick['appearance_count']}/{len(snapshots)} days)")


if __name__ == "__main__":
    main()
