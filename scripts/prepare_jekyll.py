#!/usr/bin/env python3
"""Stage existing SAGES HTML for Jekyll without rewriting the historic sources.

Each source HTML page keeps its URL, main content, anchors, and local links.
The repeated site header/nav/footer are replaced at build time by one layout.
"""
from pathlib import Path
import html
import json
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".jekyll-src"
SKIP_DIRS = {".git", ".github", ".jekyll-src", "_site", ".bundle", "node_modules", "scripts"}
HEADER = re.compile(r'<header\b[^>]*class=["\'][^"\']*site-head\b[^"\']*["\'][^>]*>', re.I)
NAV = re.compile(r'<nav\b[^>]*class=["\'][^"\']*inner-nav\b[^"\']*["\'][^>]*>[\s\S]*?</nav\s*>', re.I)
FOOTER = re.compile(r'<footer\b[^>]*class=["\'][^"\']*footer\b[^"\']*["\'][^>]*>[\s\S]*?</footer\s*>', re.I)
TITLE = re.compile(r'<title\b[^>]*>(.*?)</title>', re.I | re.S)
DESCRIPTION = re.compile(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', re.I | re.S)
BODY_END = re.compile(r'</body\s*>', re.I)
FRONTMATTER = re.compile(r'^---\s*\n')
IMG = re.compile(r'<img\b[^>]*>', re.I)

def yaml_string(value):
    return json.dumps(value, ensure_ascii=False)

def convert(source, rel):
    if FRONTMATTER.match(source):
        return source
    nav = NAV.search(source)
    footer = FOOTER.search(source)
    if not nav or not footer or nav.end() >= footer.start() or not HEADER.search(source):
        raise ValueError(f"{rel}: missing recognizable shared header, nav or footer")
    title_match = TITLE.search(source)
    desc_match = DESCRIPTION.search(source)
    title = html.unescape(re.sub(r'<[^>]+>', '', title_match.group(1)).strip()) if title_match else rel.stem
    description = html.unescape(desc_match.group(1)) if desc_match else ""
    fragment = source[nav.end():footer.start()]
    end = BODY_END.search(source, footer.end())
    # Preserve scripts that were loaded after the historic footer.
    if end:
        fragment += source[footer.end():end.start()]
    # Browser can decode images asynchronously without changing the historical URLs.
    def img_hint(match):
        tag = match.group(0)
        if 'decoding=' not in tag.lower():
            tag = tag[:-1] + ' decoding="async">'
        if 'loading=' not in tag.lower():
            tag = tag[:-1] + ' loading="lazy">'
        return tag
    fragment = IMG.sub(img_hint, fragment)
    if rel.as_posix() == 'index.html':
        fragment = fragment.replace('<!-- SAGES_RECENT_POSTS -->', '{% endraw %}{% include recent-posts.html %}{% raw %}')
    permalink = '/' + rel.as_posix()
    metadata = (
        '---\n'
        'layout: default\n'
        f'title: {yaml_string(title)}\n'
        f'description: {yaml_string(description)}\n'
        f'permalink: {yaml_string(permalink)}\n'
        '---\n'
    )
    # Legacy HTML may contain Liquid-like braces: do not interpret historic prose.
    return metadata + '{% raw %}\n' + fragment + '\n{% endraw %}\n'

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    count = 0
    failed = []
    for path in ROOT.rglob('*'):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        target = OUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix.lower() == '.html' and not str(rel).startswith(('admin/', '_layouts/', '_includes/')):
            try:
                content = path.read_text(encoding='utf-8')
                target.write_text(convert(content, rel), encoding='utf-8')
                count += 1
            except (UnicodeDecodeError, ValueError) as exc:
                failed.append(str(exc))
        else:
            shutil.copy2(path, target)
    if failed:
        print("Cannot safely migrate all HTML pages; build stopped:", file=sys.stderr)
        print("\n".join(failed), file=sys.stderr)
        sys.exit(1)
    print(f"Prepared {count} HTML pages for common Jekyll layout")

if __name__ == '__main__':
    main()
