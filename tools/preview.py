# -*- coding: utf-8 -*-
"""เรนเดอร์รูปทั้งหมดในไฟล์ชุดข้อสอบเป็นภาพเดียว:  python3 tools/preview.py content/x/set1.py out.png"""
import os, re, runpy, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
qs = runpy.run_path(sys.argv[1])["QUESTIONS"]; H = []
for i, q in enumerate(qs, 1):
    fs = re.findall(r"<svg\b.*?</svg>", " ".join([str(q["q"]), *map(str, q.get("choices") or []), str(q["sol"])]), flags=re.S)
    if fs: H.append(f'<div class="b"><b>ข้อ {i}</b><div class="r">{"".join(fs)}</div></div>')
if not H: sys.exit("ไม่มีรูปในไฟล์นี้")
html = '<meta charset="utf-8"><style>:root{--accent:#2c5d8f;--muted:#6b6f7a}body{margin:10px;font:15px sans-serif;color:#1f2430;background:#fffdf8;columns:2}.b{break-inside:avoid;border:1px solid #ccc;margin:0 0 10px;padding:6px}.r{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end}</style>' + "".join(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); g = b.new_page(viewport=dict(width=1000, height=600)); g.set_content(html); g.screenshot(path=sys.argv[2], full_page=True); b.close()
