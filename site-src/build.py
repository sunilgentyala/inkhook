#!/usr/bin/env python3
"""Wrap site-src/page.html into a standalone docs/index.html for GitHub Pages.

The page source is written in the shape the Artifact tool expects (no doctype, html, head or body),
so the same file serves both. Run from anywhere: python site-src/build.py
"""
import os
import re

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(root, "site-src", "page.html"), encoding="utf-8") as f:
    src = f.read()

# Pull head-level elements (title, meta, link, style) to the top, the rest is body content.
head_parts = []
for pat in (r"<title>.*?</title>", r"<meta [^>]*>", r"<link [^>]*>", r"<style>.*?</style>"):
    for m in re.finditer(pat, src, flags=re.S):
        head_parts.append(m.group(0))
        src = src.replace(m.group(0), "", 1)

html = (
    "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
    "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
    "<meta name=\"description\" content=\"Seventeen free agent skills for LinkedIn, X, Threads and newsletters, with a voice editor that scores drafts against your own posts.\">\n"
    + "\n".join(head_parts) + "\n</head>\n<body>\n" + src.strip() + "\n</body>\n</html>\n"
)
os.makedirs(os.path.join(root, "docs"), exist_ok=True)
with open(os.path.join(root, "docs", "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("wrote docs/index.html (%d bytes)" % len(html.encode("utf-8")))
