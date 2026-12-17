#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Недельный отчёт в стилях Claymorphism / Vibrant / Gradient Mesh."""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import base as B
from themes import THEMES

OUT = pathlib.Path(__file__).parent.parent / 'otchety'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

EXTRA = '''<section><h2>Главное за неделю</h2>
<div class="sum">
<div class="s1"><b>Марки авто</b> забрали 44% бюджета и дали половину всех заявок —
31 штуку по 2,29 $. Самое эффективное направление недели.</div>
<div class="s2"><b>Общие запросы СТО</b> — 50,07 $ на 15 заявок по 3,34 $.
Дороже всех, при этом второй по расходу.</div>
<div class="s3"><b>Проточка дисков</b> за неделю не открутила ничего.</div>
</div></section>'''

# оформление блока «главное» подогнано под каждый стиль
SUM_CSS = {
'17-clay': '''
.sum{display:flex;gap:10px}
.sum>div{flex:1;border-radius:22px;padding:12px 14px;font-size:8.5pt;line-height:1.35;
 background:#fff;box-shadow:0 7px 0 #d9ddfb}
.sum .s1{background:#e4dbff;box-shadow:0 7px 0 #c6b6f5}
.sum .s2{background:#ffd6e7;box-shadow:0 7px 0 #f3b5cf}
.sum b{font-weight:900}
''',
'08-vibrant': '''
.sum{display:flex;gap:9px}
.sum>div{flex:1;border-radius:14px;padding:13px 15px;font-size:8.5pt;line-height:1.35;
 background:#f4f4f5}
.sum .s1{background:#4338ca;color:#fff}
.sum .s2{background:#101014;color:#fff}
.sum b{font-weight:900}
''',
'16-gradient-mesh': '''
.sum{display:flex;gap:9px}
.sum>div{flex:1;border-radius:14px;padding:13px 15px;font-size:8.5pt;line-height:1.35;
 background:#fff;border:1px solid #e9ebf3}
.sum .s1{background:linear-gradient(135deg,#7c3aed,#a855f7);color:#fff;border:none}
.sum .s2{background:linear-gradient(135deg,#2563eb,#4f46e5);color:#fff;border:none}
.sum b{font-weight:800}
'''}

for slug in ('17-clay', '08-vibrant', '16-gradient-mesh'):
    t = next(x for x in THEMES if x['slug'] == slug)
    html = B.page(t['css'] + SUM_CSS[slug], t['font'], t['margin'], 'ДАСТО — СТО',
                  'Google Ads · отчёт за неделю', B.WEEKLABEL,
                  B.KPI_WEEK, B.WEEK_ROWS, B.WEEK_TABLE, B.WTOT, EXTRA)
    name = f'nedelya-{slug}'
    h = OUT / f'{name}.html'
    h.write_text(html, encoding='utf-8')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=5000',
                    f'--print-to-pdf={OUT / (name + ".pdf")}', h.as_uri()],
                   check=True, capture_output=True)
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--window-size=950,900',
                    '--virtual-time-budget=5000',
                    f'--screenshot={OUT / (name + ".png")}', h.as_uri()],
                   check=True, capture_output=True)
    print(name, '·', t['name'])
