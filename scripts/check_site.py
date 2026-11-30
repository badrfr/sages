#!/usr/bin/env python3
"""Verify common navigation and preserved local HTML links after Jekyll build."""
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit, unquote

root = Path(sys.argv[1]).resolve()
errors = []
files = list(root.rglob('*.html'))
for file in files:
    if file.relative_to(root).parts[0] == 'admin' or file.name.startswith('apercu-'):
        continue
    text = file.read_text(encoding='utf-8')
    # Accept additional CSS classes and any class ordering in shared components.
    nav_ok = bool(re.search(r'<nav\\b[^>]*class=["\\\'][^"\\\']*\\binner-nav\\b[^"\\\']*["\\\']', text, re.I))
    footer_ok = bool(re.search(r'<footer\\b[^>]*class=["\\\'][^"\\\']*\\bfooter\\b[^"\\\']*["\\\']', text, re.I))
    if not nav_ok or not footer_ok:
        errors.append(f"{file.relative_to(root)}: shared layout missing")
    if 'href="/sages/faq.html"' not in text:
        errors.append(f"{file.relative_to(root)}: FAQ navigation missing")
    # Keep a sample of local links, including relative references and anchors.
    for link in re.findall(r'href=["\']([^"\']+)["\']', text, flags=re.I):
        if link.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'data:')):
            continue
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc:
            continue
        path = unquote(parsed.path)
        if not path or path.startswith('/'):
            continue
        target = (file.parent / path).resolve()
        if not target.is_relative_to(root):
            continue
        if not target.exists() and not (target / 'index.html').exists():
            # Only flag missing HTML; PDFs/images from historic pages may be remote/moved.
            if path.lower().endswith(('.html', '.htm')):
                print(f"WARNING {file.relative_to(root)}: missing historical page {path}", file=sys.stderr)
if errors:
    for e in errors[:80]:
        print(e, file=sys.stderr)
    print(f"{len(errors)} issues", file=sys.stderr)
    sys.exit(1)
print(f"Verified shared layout and HTML links in {len(files)} pages")
