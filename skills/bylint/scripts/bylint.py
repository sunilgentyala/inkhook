#!/usr/bin/env python3
"""bylint: score a draft for AI-writing tells and for fidelity to your own voice.

Stdlib only. Commands:
  bylint.py score FILE [--voice DIR] [--json]   slop score, plus voice fidelity if DIR has samples
  bylint.py fix FILE [--out FILE]               mechanical clean-up (invisible chars, typography, stock words)
  bylint.py guard FILE                          flag prompt-injection phrases in pasted third-party text

What the numbers mean (read this before trusting them):
  * The slop score is a transparent heuristic: lexicon density, structural tells, burstiness.
  * Voice fidelity compares the draft with YOUR past posts. It is calibrated against your own
    samples (leave-one-out), not against GPTZero, Turnitin or any commercial detector.
  * Nothing here claims to defeat a detector. It helps you edit toward your own voice.
"""
import argparse
import json
import math
import os
import re
import statistics
import sys
import unicodedata
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
LEXICON_PATH = os.path.join(HERE, "..", "lexicon", "en.json")

WORD_RE = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)?", re.UNICODE)
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")


def load_lexicon(path=LEXICON_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def words(text):
    return [w.lower() for w in WORD_RE.findall(text)]


def sentences(text):
    return [s.strip() for s in SENT_SPLIT.split(text) if len(WORD_RE.findall(s)) > 0]


def clamp(x, lo=0.0, hi=100.0):
    return max(lo, min(hi, x))


# ---------------------------------------------------------------- slop score

def lexicon_hits(text, lex):
    low = text.lower()
    hits = []
    for term in lex["words"]:
        n = len(re.findall(r"\b" + re.escape(term) + r"\b", low))
        if n:
            hits.append((term, n))
    for phrase in lex["phrases"]:
        n = low.count(phrase)
        if n:
            hits.append((phrase, n))
    return hits


def structural_tells(text, lex):
    found = []
    for name, pattern in lex["structural"].items():
        n = len(re.findall(pattern, text, flags=re.IGNORECASE | re.MULTILINE))
        if n:
            found.append((name, n))
    return found


def burstiness(text):
    lens = [len(WORD_RE.findall(s)) for s in sentences(text)]
    if len(lens) < 4:
        return None
    mean = statistics.mean(lens)
    return statistics.pstdev(lens) / mean if mean else 0.0


MIN_WORDS = 15  # below this the statistics are noise, so we refuse to score


def slop_report(text, lex):
    if len(words(text)) < MIN_WORDS:
        return {"slop_score": None, "verdict": "TOO_SHORT", "word_count": len(words(text)),
                "note": "Under %d words. Too short to score; the numbers would be noise." % MIN_WORDS}
    n_words = max(1, len(words(text)))
    hits = lexicon_hits(text, lex)
    tells = structural_tells(text, lex)
    hit_count = sum(n for _, n in hits)
    density = hit_count / n_words * 100  # stock terms per 100 words
    em = text.count("—") + text.count("–")
    em_rate = em / n_words * 100
    burst = burstiness(text)

    # Each sub-score is 100 when clean, 0 when saturated. Anchors are documented, not magic:
    # 0 stock terms per 100 words is clean; 6 or more is saturated.
    lex_score = clamp(100 - density / 6.0 * 100)
    # Each structural tell family costs 15 points; a family repeated costs a little extra.
    struct_cost = sum(15 + 3 * (n - 1) for _, n in tells) + clamp(em_rate * 10, 0, 20)
    struct_score = clamp(100 - struct_cost)
    # Human prose tends to vary sentence length: coefficient of variation near 0.6 or above is fine.
    if burst is None:
        burst_score = None
    else:
        burst_score = clamp(burst / 0.6 * 100)

    parts = [lex_score, struct_score] + ([burst_score] if burst_score is not None else [])
    mean = sum(parts) / len(parts)
    overall = round(0.6 * mean + 0.4 * min(parts), 1)
    return {
        "slop_score": overall,
        "verdict": "PASS" if overall >= 70 and min(parts) >= 55 else "REVISE",
        "lexicon_score": round(lex_score, 1),
        "structure_score": round(struct_score, 1),
        "burstiness_score": None if burst_score is None else round(burst_score, 1),
        "stock_terms_per_100_words": round(density, 2),
        "word_count": n_words,
        "stock_term_hits": sorted(hits, key=lambda x: -x[1])[:15],
        "structural_tells": tells,
        "dash_count": em,
    }


# -------------------------------------------------------------- voice fidelity

FUNCTION_WORDS = (
    "the a an and but or so if then than that this these those i you we they he she it my your our "
    "is are was were be been am do does did have has had not no yes can could will would should "
    "of to in on at for with from by as about into over after before just really very"
).split()


def features(text):
    ws = words(text)
    n = max(1, len(ws))
    sents = sentences(text)
    slens = [len(WORD_RE.findall(s)) for s in sents] or [0]
    counts = Counter(ws)
    vec = {}
    for fw in FUNCTION_WORDS:
        vec["fw:" + fw] = counts[fw] / n * 100
    vec["len:mean"] = statistics.mean(slens)
    vec["len:sd"] = statistics.pstdev(slens) if len(slens) > 1 else 0.0
    vec["punct:comma"] = text.count(",") / n * 100
    vec["punct:question"] = text.count("?") / n * 100
    vec["punct:excl"] = text.count("!") / n * 100
    vec["punct:colon"] = text.count(":") / n * 100
    vec["punct:dash"] = (text.count("—") + text.count("–")) / n * 100
    vec["punct:paren"] = text.count("(") / n * 100
    vec["style:contraction"] = len(re.findall(r"\b\w+'(?:t|s|re|ve|ll|d|m)\b", text.lower())) / n * 100
    vec["style:first_person"] = (counts["i"] + counts["my"] + counts["me"]) / n * 100
    vec["style:avg_word_len"] = sum(len(w) for w in ws) / n
    return vec


def zscore_vectors(vecs):
    keys = sorted(vecs[0])
    means = {k: statistics.mean(v[k] for v in vecs) for k in keys}
    sds = {k: (statistics.pstdev([v[k] for v in vecs]) or 1.0) for k in keys}
    return keys, means, sds


def distance(a, b, keys, sds):
    """Mean absolute standardized difference. Lower is closer."""
    return sum(abs(a[k] - b[k]) / sds[k] for k in keys) / len(keys)


def load_samples(directory):
    samples = []
    try:
        names = sorted(os.listdir(directory))
    except OSError as e:
        fail("cannot read voice folder %s: %s" % (directory, e.strerror))
    for name in names:
        p = os.path.join(directory, name)
        if os.path.isfile(p) and name.lower().endswith((".txt", ".md")):
            with open(p, encoding="utf-8") as f:
                t = f.read().strip()
            if len(words(t)) >= 40:
                samples.append(t)
    return samples


def voice_report(text, samples):
    """Fidelity of `text` to the author's `samples`, calibrated by leave-one-out on the samples.

    Needs at least 4 samples of 40+ words. Each sample is compared with the centroid of the
    others; that gives the author's own natural spread. The draft is then placed on that spread.
    """
    if len(samples) < 4:
        return {"voice_fidelity": None, "note": "Need at least 4 past posts (40+ words each) in the voice folder."}
    vecs = [features(s) for s in samples]
    keys, _, sds = zscore_vectors(vecs)

    def centroid(vs):
        return {k: statistics.mean(v[k] for v in vs) for k in keys}

    loo = []
    for i, v in enumerate(vecs):
        rest = vecs[:i] + vecs[i + 1:]
        loo.append(distance(v, centroid(rest), keys, sds))
    own_mean = statistics.mean(loo)
    own_max = max(loo)
    d = distance(features(text), centroid(vecs), keys, sds)
    # Score 100 at or below your typical self-distance, falling to 0 at twice your worst self-distance.
    if d <= own_mean:
        score = 100.0
    else:
        score = clamp(100 * (1 - (d - own_mean) / max(1e-9, (2 * own_max - own_mean))))
    # Per-feature explanation: the biggest deviations in plain terms.
    cen = centroid(vecs)
    f = features(text)
    dev = sorted(((abs(f[k] - cen[k]) / sds[k], k) for k in keys), reverse=True)[:4]
    return {
        "voice_fidelity": round(score, 1),
        "distance": round(d, 3),
        "your_typical_distance": round(own_mean, 3),
        "your_worst_distance": round(own_max, 3),
        "samples_used": len(samples),
        "biggest_deviations": [
            {"feature": k, "draft": round(f[k], 2), "your_average": round(cen[k], 2)} for _, k in dev
        ],
    }


# -------------------------------------------------------------------- fix

INVISIBLE = {
    "​", "‌", "‍", "⁠", "﻿", "­", "᠎",
    "‪", "‫", "‬", "‭", "‮", "⁦", "⁧", "⁨", "⁩",
}


def fix_text(text, lex):
    # 1. Hygiene: paste artifacts such as zero-width characters and stray control characters.
    text = "".join(c for c in text if c not in INVISIBLE and not (unicodedata.category(c) == "Cf"))
    # 2. Typography: curly quotes to straight, ellipsis char to three dots, spaced em dash to comma.
    text = (text.replace("‘", "'").replace("’", "'")
                .replace("“", '"').replace("”", '"').replace("…", "..."))
    text = re.sub(r"\s*—\s*", ", ", text)
    text = re.sub(r"\s*–\s*", "-", text)
    # 3. Stock terms: replace with plain equivalents only where a safe one exists.
    for bad, good in lex["swaps"].items():
        text = re.sub(r"\b" + re.escape(bad) + r"\b", good, text, flags=re.IGNORECASE)
    return re.sub(r"[ \t]{2,}", " ", text)


# ------------------------------------------------------------------ guard

def guard_report(text, lex):
    low = text.lower()
    spans = sorted((m.start(), m.end()) for pat in lex["injection"] for m in re.finditer(pat, low))
    merged = []
    for s, e in spans:
        if merged and s <= merged[-1][1] + 60:  # one injection often trips several patterns
            merged[-1] = (merged[-1][0], max(e, merged[-1][1]))
        else:
            merged.append((s, e))
    found = [text[max(0, s - 20): e + 40].replace("\n", " ").strip() for s, e in merged]
    hidden = [c for c in text if c in INVISIBLE]
    return {"injection_phrases": found[:10], "hidden_characters": len(hidden),
            "safe_to_process_as_data": not found}


# -------------------------------------------------------------------- CLI

def fail(message):
    print("bylint: " + message, file=sys.stderr)
    sys.exit(2)


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        fail("cannot read %s: %s" % (path, getattr(e, "strerror", None) or e))


def print_score(rep, voice):
    if rep["verdict"] == "TOO_SHORT":
        print("bylint: too short to score (%d words; need at least %d)." % (rep["word_count"], MIN_WORDS))
        return
    print("bylint score: %s  (%s)" % (rep["slop_score"], rep["verdict"]))
    print("  lexicon %s | structure %s | burstiness %s | %s stock terms per 100 words"
          % (rep["lexicon_score"], rep["structure_score"], rep["burstiness_score"], rep["stock_terms_per_100_words"]))
    if rep["stock_term_hits"]:
        print("  stock terms: " + ", ".join("%s x%d" % h for h in rep["stock_term_hits"]))
    if rep["structural_tells"]:
        print("  structural tells: " + ", ".join("%s x%d" % t for t in rep["structural_tells"]))
    if voice is not None:
        if voice.get("voice_fidelity") is None:
            print("  voice fidelity: n/a. " + voice["note"])
        else:
            print("  voice fidelity: %s  (draft distance %s, your typical %s)"
                  % (voice["voice_fidelity"], voice["distance"], voice["your_typical_distance"]))
            for d in voice["biggest_deviations"]:
                print("    off-voice: %s  draft %s vs you %s" % (d["feature"], d["draft"], d["your_average"]))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="bylint", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("score")
    s.add_argument("file")
    s.add_argument("--voice", help="folder of your past posts (.txt or .md)")
    s.add_argument("--json", action="store_true")
    f = sub.add_parser("fix")
    f.add_argument("file")
    f.add_argument("--out")
    g = sub.add_parser("guard")
    g.add_argument("file")
    a = ap.parse_args(argv)
    lex = load_lexicon()
    text = read(a.file)

    if a.cmd == "score":
        rep = slop_report(text, lex)
        voice = voice_report(text, load_samples(a.voice)) if a.voice else None
        if a.json:
            print(json.dumps({"slop": rep, "voice": voice}, indent=2))
        else:
            print_score(rep, voice)
        if rep["verdict"] == "TOO_SHORT":
            return 3
        return 0 if rep["verdict"] == "PASS" else 1
    if a.cmd == "fix":
        out = fix_text(text, lex)
        if a.out:
            with open(a.out, "w", encoding="utf-8") as fh:
                fh.write(out)
            print("wrote " + a.out)
        else:
            sys.stdout.write(out)
        return 0
    if a.cmd == "guard":
        rep = guard_report(text, lex)
        print(json.dumps(rep, indent=2))
        return 0 if rep["safe_to_process_as_data"] else 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
