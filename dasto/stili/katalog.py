#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Контактный лист: все 20 стилей на одном развороте."""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from themes import THEMES

OUT = pathlib.Path(__file__).parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

cells = ''.join(f'''<figure><div class="sh"><img src="{t['slug']}.png"></div>
<figcaption><b>{i+1}. {t['name']}</b><span>{t['note']}</span></figcaption></figure>'''
    for i, t in enumerate(THEMES))

html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap"
 rel="stylesheet"><style>
@page {{ size:A4; margin:9mm; }}
*{{box-sizing:border-box}}
body{{margin:0;font:9pt/1.35 Inter,sans-serif;color:#0f172a;background:#fff}}
h1{{font-size:15pt;margin:0;letter-spacing:-.5px}}
.top{{display:flex;justify-content:space-between;align-items:baseline;
 border-bottom:2px solid #0f172a;padding-bottom:7px;margin-bottom:11px}}
.top span{{font-size:8pt;color:#64748b}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}}
figure{{margin:0;break-inside:avoid}}
.sh{{border:1px solid #e2e8f0;border-radius:6px;overflow:hidden;background:#fff;
 aspect-ratio:950/760}}
img{{width:100%;display:block}}
figcaption{{margin-top:5px;font-size:7.5pt;line-height:1.3}}
figcaption b{{display:block;font-size:8.5pt;letter-spacing:-.1px}}
figcaption span{{color:#64748b}}
</style></head><body>
<div class="top"><h1>Каталог стилей отчёта</h1>
<span>ui-ux-pro-max · 20 вариантов · одни и те же данные</span></div>
<div class="grid">{cells}</div></body></html>'''

h = OUT / 'katalog.html'
h.write_text(html, encoding='utf-8')
subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                '--virtual-time-budget=8000', '--allow-file-access-from-files',
                f'--print-to-pdf={OUT / "katalog.pdf"}', h.as_uri()],
               check=True, capture_output=True)
subprocess.run([CHROME, '--headless', '--disable-gpu', '--window-size=1000,1250',
                '--virtual-time-budget=8000', '--allow-file-access-from-files',
                f'--screenshot={OUT / "katalog.png"}', h.as_uri()],
               check=True, capture_output=True)
print(OUT / 'katalog.pdf')
