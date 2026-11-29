#!/usr/bin/env python3
"""ink-fold: show what a reader sees before the "see more" fold, and check platform limits.

Usage: fold.py PLATFORM FILE [--limits PATH]
PLATFORM is one of: linkedin, x, threads, newsletter-subject, newsletter-preheader

Limits live in platforms.json. Hard limits are published by the platforms. The linkedin fold is an
approximation that platforms change without notice, so treat it as a planning aid, not a promise.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_LIMITS = os.path.join(HERE, "..", "platforms.json")


def preview(text, platform, limits):
    cfg = limits[platform]
    body = text.strip("\n")
    fold = cfg.get("fold")
    hard = cfg["hard_limit"]
    chars = len(body)
    lines = body.split("\n")
    report = {"platform": platform, "chars": chars, "hard_limit": hard, "warnings": []}
    if not body.strip():
        report["warnings"].append("The draft is empty.")
    if chars > hard:
        report["warnings"].append("Over the hard limit by %d characters." % (chars - hard))
    if fold:
        visible = body[:fold]
        # Back off to the last whole word so the preview matches how a clamp looks.
        if len(body) > fold and not body[fold].isspace():
            cut = visible.rfind(" ")
            visible = visible[:cut] if cut > fold * 0.6 else visible
        report["fold_chars"] = fold
        report["visible"] = visible
        report["hidden_chars"] = max(0, chars - len(visible))
        first_break = body.find("\n")
        if first_break == -1 or first_break > fold:
            report["warnings"].append("First line is longer than the fold, so the hook is cut mid-thought.")
        if len(visible.strip()) < 40:
            report["warnings"].append("Hook is under 40 characters; there may be too little to earn the click.")
        if chars > fold and ("?" not in visible and ":" not in visible and len(lines) > 1):
            report["notes"] = "Nothing before the fold signals that more is coming. Consider an open loop."
    else:
        report["visible"] = body
        report["hidden_chars"] = 0
    if cfg.get("note"):
        report["platform_note"] = cfg["note"]
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("platform")
    ap.add_argument("file")
    ap.add_argument("--limits", default=DEFAULT_LIMITS)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    with open(a.limits, encoding="utf-8") as f:
        limits = json.load(f)
    if a.platform not in limits:
        print("Unknown platform. Choose from: " + ", ".join(sorted(limits)), file=sys.stderr)
        return 2
    try:
        with open(a.file, encoding="utf-8") as f:
            draft = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print("fold: cannot read %s: %s" % (a.file, getattr(e, "strerror", None) or e), file=sys.stderr)
        return 2
    rep = preview(draft, a.platform, limits)
    if a.json:
        print(json.dumps(rep, indent=2))
    else:
        print("%s: %d / %d characters" % (rep["platform"], rep["chars"], rep["hard_limit"]))
        if "fold_chars" in rep:
            print("Visible before the fold (about %d chars):" % rep["fold_chars"])
            print("  | " + rep["visible"].replace("\n", "\n  | "))
            print("Hidden behind \"see more\": %d chars" % rep["hidden_chars"])
        for w in rep["warnings"]:
            print("WARN: " + w)
        if "notes" in rep:
            print("NOTE: " + rep["notes"])
        if "platform_note" in rep:
            print("(" + rep["platform_note"] + ")")
    return 1 if rep["warnings"] else 0


if __name__ == "__main__":
    sys.exit(main())
