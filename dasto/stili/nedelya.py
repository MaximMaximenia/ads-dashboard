#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Недельный отчёт в стиле Neubrutalism."""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import base as B
from themes import THEMES

OUT = pathlib.Path(__file__).parent.parent / 'otchety'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
T = next(t for t in THEMES if t['slug'] == '01-neubrutalism')

EXTRA = '''<section><h2>Главное за неделю</h2>
<div class="sum">
<div class="s1"><b>Марки авто</b> забрали 44% бюджета и дали половину всех заявок —
31 штуку по 2,29 $. Самое эффективное направление недели.</div>
<div class="s2"><b>Общие запросы СТО</b> — 50,07 $ на 15 заявок по 3,34 $.
Дороже всех, при этом второй по расходу.</div>
<div class="s3"><b>Проточка дисков</b> за неделю не открутила ничего.</div>
</div></section>'''

EXTRA_CSS = '''
.sum{display:flex;gap:10px}
.sum>div{flex:1;border:2.5px solid #000;box-shadow:4px 4px 0 #000;padding:9px 11px;
 font-size:8.5pt;font-weight:500;line-height:1.35}
.sum .s1{background:#c4a7f5}.sum .s2{background:#4d7cfe;color:#fff}
.sum .s3{background:#fff}
.sum b{font-weight:700;text-transform:uppercase}
'''

html = B.page(T['css'] + EXTRA_CSS, T['font'], T['margin'], 'ДАСТО — СТО',
              'Google Ads · отчёт за неделю', B.WEEKLABEL,
              B.KPI_WEEK, B.WEEK_ROWS, B.WEEK_TABLE, B.WTOT, EXTRA)

h = OUT / 'dasto-nedelya-2026-11-13.html'
h.write_text(html, encoding='utf-8')
pdf = OUT / 'dasto-nedelya-2026-11-13.pdf'
subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                '--virtual-time-budget=4000', f'--print-to-pdf={pdf}', h.as_uri()],
               check=True, capture_output=True)
subprocess.run([CHROME, '--headless', '--disable-gpu', '--window-size=950,900',
                '--virtual-time-budget=4000',
                f'--screenshot={OUT / "nedelya-prev.png"}', h.as_uri()],
               check=True, capture_output=True)
print(pdf)
