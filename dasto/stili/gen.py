#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import base as B
from themes import THEMES

OUT = pathlib.Path(__file__).parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def render(name, html, shot=True):
    h = OUT / f'{name}.html'
    h.write_text(html, encoding='utf-8')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=4000',
                    f'--print-to-pdf={OUT / (name + ".pdf")}', h.as_uri()],
                   check=True, capture_output=True)
    if shot:
        subprocess.run([CHROME, '--headless', '--disable-gpu', '--window-size=950,760',
                        '--virtual-time-budget=4000',
                        f'--screenshot={OUT / (name + ".png")}', h.as_uri()],
                       check=True, capture_output=True)


for t in THEMES:
    html = B.page(t['css'], t['font'], t['margin'], 'ДАСТО — СТО',
                  f"Google Ads · стиль «{t['name']}»", B.DAY,
                  B.KPI_DAY, B.DAY_ROWS, B.DAY_ROWS, B.DTOT)
    render(t['slug'], html)
    print(t['slug'], '·', t['name'])
