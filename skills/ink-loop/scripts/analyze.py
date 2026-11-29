#!/usr/bin/env python3
"""ink-loop: turn an exported analytics CSV into a short, honest summary and a plan nudge.

Usage: analyze.py FILE.csv [--out summary.md] [--min-posts 8]

Accepts exports from LinkedIn, X, Threads or a hand-kept sheet. Column names are matched loosely
(case and punctuation ignored). Needed: impressions (or views) plus at least one of reactions,
likes, comments, reposts, shares, saves, clicks. Optional: date, platform, hook, text, url.
Nothing is uploaded anywhere; this is local arithmetic on your file.
"""
import argparse
import csv
import re
import statistics
import sys
from collections import defaultdict
from datetime import datetime

ALIASES = {
    "impressions": ["impressions", "views", "impression", "reach"],
    "reactions": ["reactions", "likes", "like", "favorites"],
    "comments": ["comments", "replies", "reply"],
    "reposts": ["reposts", "shares", "retweets", "reshares"],
    "saves": ["saves", "bookmarks", "save"],
    "clicks": ["clicks", "linkclicks", "urlclicks"],
    "date": ["date", "posted", "createdat", "publishdate", "time", "postdate"],
    "platform": ["platform", "network"],
    "hook": ["hook", "hooktype", "format", "formula"],
    "text": ["text", "post", "content", "title", "posttitle"],
    "url": ["url", "link", "permalink", "posturl"],
}
DATE_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d %H:%M:%S", "%b %d, %Y", "%Y-%m-%dT%H:%M:%S"]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def map_columns(header):
    normalized = {norm(h): h for h in header}
    mapping = {}
    for canon, names in ALIASES.items():
        for n in names:
            if n in normalized:
                mapping[canon] = normalized[n]
                break
    return mapping


def to_num(v):
    if v is None:
        return 0.0
    v = str(v).strip().replace(",", "").replace("%", "")
    if v in ("", "-", "n/a", "N/A"):
        return 0.0
    try:
        return float(v)
    except ValueError:
        return 0.0


def parse_date(v):
    v = (v or "").strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(v[:19] if "T" in v or " " in v else v, fmt)
        except ValueError:
            continue
    return None


def load(path):
    try:
        f = open(path, newline="", encoding="utf-8-sig")
    except OSError as e:
        raise SystemExit("analyze: cannot read %s: %s" % (path, e.strerror))
    with f:
        reader = csv.DictReader(f)
        mapping = map_columns(reader.fieldnames or [])
        if "impressions" not in mapping:
            raise SystemExit("No impressions or views column found. Columns seen: %s" % reader.fieldnames)
        engage_cols = [c for c in ("reactions", "comments", "reposts", "saves", "clicks") if c in mapping]
        if not engage_cols:
            raise SystemExit("No engagement columns found (reactions, comments, reposts, saves, clicks).")
        rows = []
        for r in reader:
            imp = to_num(r[mapping["impressions"]])
            if imp <= 0:
                continue
            eng = sum(to_num(r[mapping[c]]) for c in engage_cols)
            d = parse_date(r[mapping["date"]]) if "date" in mapping else None
            rows.append({
                "impressions": imp,
                "engagement": eng,
                "rate": eng / imp * 100,
                "comments": to_num(r[mapping["comments"]]) if "comments" in mapping else 0,
                "saves": to_num(r[mapping["saves"]]) if "saves" in mapping else 0,
                "date": d,
                "platform": (r[mapping["platform"]] if "platform" in mapping else "all") or "all",
                "hook": (r[mapping["hook"]] if "hook" in mapping else "") or "",
                "text": (r[mapping["text"]] if "text" in mapping else "") or "",
            })
    return rows, engage_cols


def group_stats(rows, key):
    groups = defaultdict(list)
    for r in rows:
        k = key(r)
        if k:
            groups[k].append(r["rate"])
    return {k: (len(v), statistics.median(v)) for k, v in groups.items()}


def summarize(rows, engage_cols, min_posts=8):
    out = []
    n = len(rows)
    rates = [r["rate"] for r in rows]
    med = statistics.median(rates)
    out.append("# Analytics summary\n")
    out.append("%d posts. Engagement counted from: %s." % (n, ", ".join(engage_cols)))
    out.append("Median engagement rate: **%.2f%%**. Median impressions: **%d**.\n"
               % (med, statistics.median(r["impressions"] for r in rows)))
    if n < min_posts:
        out.append("> Only %d posts. Below %d, patterns are noise. Treat everything below as a question to test, not a finding.\n"
                   % (n, min_posts))
    ranked = sorted(rows, key=lambda r: r["rate"], reverse=True)
    out.append("## Top 3 by engagement rate")
    for r in ranked[:3]:
        out.append("- %.2f%% on %d impressions: %s" % (r["rate"], r["impressions"], (r["text"][:90] or "(no text column)")))
    out.append("\n## Bottom 3")
    for r in ranked[-3:]:
        out.append("- %.2f%% on %d impressions: %s" % (r["rate"], r["impressions"], (r["text"][:90] or "(no text column)")))

    hooks = group_stats(rows, lambda r: r["hook"].strip().lower())
    if hooks:
        out.append("\n## By hook type (median engagement rate)")
        for k, (c, m) in sorted(hooks.items(), key=lambda kv: -kv[1][1]):
            flag = "" if c >= 3 else "  (fewer than 3 posts, ignore)"
            out.append("- %s: %.2f%% over %d posts%s" % (k, m, c, flag))
    days = group_stats(rows, lambda r: r["date"].strftime("%A") if r["date"] else "")
    if days:
        out.append("\n## By weekday (median engagement rate)")
        for k, (c, m) in sorted(days.items(), key=lambda kv: -kv[1][1]):
            flag = "" if c >= 3 else "  (fewer than 3 posts, ignore)"
            out.append("- %s: %.2f%% over %d posts%s" % (k, m, c, flag))

    # Plan nudge: only recommend from groups with real support.
    out.append("\n## Nudge for next week's plan")
    solid_hooks = {k: v for k, v in hooks.items() if v[0] >= 3}
    if n >= min_posts and solid_hooks:
        best = max(solid_hooks.items(), key=lambda kv: kv[1][1])
        worst = min(solid_hooks.items(), key=lambda kv: kv[1][1])
        out.append("- Lean into **%s** (median %.2f%%). Cut or rework **%s** (median %.2f%%)." % (best[0], best[1][1], worst[0], worst[1][1]))
        out.append("- Caveat: correlation in your own small sample. Run each at least twice more before dropping anything.")
    else:
        out.append("- Not enough tagged posts to recommend anything. Add a `hook` column to your sheet and re-run after 8 or more posts.")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--out")
    ap.add_argument("--min-posts", type=int, default=8)
    a = ap.parse_args(argv)
    rows, cols = load(a.file)
    if not rows:
        raise SystemExit("No rows with impressions greater than zero.")
    md = summarize(rows, cols, a.min_posts)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(md)
        print("wrote " + a.out)
    else:
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
