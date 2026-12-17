#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Пять вариантов оформления отчёта ДАСТО на одних и тех же данных."""
import subprocess, pathlib

OUT = pathlib.Path(__file__).parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

DAY = '13 ноября 2026'
KPI = [('Расход', '35,25 $'), ('Заявки', '9'), ('Цена заявки', '3,92 $'),
       ('Клики', '67'), ('Цена клика', '0,53 $'), ('CTR', '10,0%')]
# направление, расход, клики, заявки, cpa, cpc, цвет
DAY_ROWS = [
    ('Общие запросы СТО', 19.64, 29, 4, '4,91 $', '0,68 $', '#2563eb'),
    ('Развал',             4.25, 11, 3, '1,42 $', '0,39 $', '#ea580c'),
    ('Регулировка фар',    4.20, 11, 1, '4,20 $', '0,38 $', '#0891b2'),
    ('Марки авто',         7.16, 16, 1, '7,16 $', '0,45 $', '#7c3aed'),
]
WEEK = [('Марки авто', 71.02, 146, 31, '2,29', '#7c3aed'),
        ('Общие запросы СТО', 50.07, 86, 15, '3,34', '#2563eb'),
        ('Регулировка фар', 25.77, 72, 8, '3,22', '#0891b2'),
        ('Развал', 13.99, 39, 7, '2,00', '#ea580c'),
        ('Проточка дисков', 0.0, 0, 0, '—', '#64748b')]
WTOT = ('160,85', '343', '61', '2,64')
TERMS = [('Развал', '#ea580c', [('развал схождение минск уручье', '0,67 $'),
                                ('развал схождение минск уручье', '0,28 $'),
                                ('развал схождение минск', '0,53 $')]),
         ('Общие запросы СТО', '#2563eb', [('сто уручье', '0,58 $'),
                                           ('сто минск первомайский район', '0,37 $')]),
         ('Регулировка фар', '#0891b2', [('регулировка фар минск', '1,37 $')]),
         ('Марки авто', '#7c3aed', [('ремонт хендай', '0,29 $')])]
NOTE = 'Конверсии доезжают до трёх суток — цифры за последние дни ещё подрастут.'
MAXCOST = max(r[1] for r in DAY_ROWS)
WMAXC = max(r[1] for r in WEEK)
WMAXV = max(r[3] for r in WEEK)


def ru(v, f='{:.2f}'):
    return f.format(v).replace('.', ',')


SHELL = '''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<link href="{font}" rel="stylesheet"><style>
@page {{ size:A4; margin:{margin}; }}
* {{ box-sizing:border-box; }}
{css}
</style></head><body>{body}</body></html>'''


# ─────────────────────────── 1. Swiss Modernism 2.0 ───────────────────────────
def swiss():
    css = '''
:root { --ink:#000; --paper:#fff; --grey:#f2f2f2; --mute:#8a8a8a; --accent:#ff3b00;
        --u:8px; }
body { margin:0; background:var(--paper); color:var(--ink);
  font:10pt/1.35 Inter,Helvetica,Arial,sans-serif; font-weight:400; }
.grid { display:grid; grid-template-columns:repeat(12,1fr); gap:var(--u); }
header { display:grid; grid-template-columns:repeat(12,1fr); gap:var(--u);
  border-bottom:3px solid var(--ink); padding-bottom:calc(var(--u)*1.5);
  margin-bottom:calc(var(--u)*3); align-items:end; }
h1 { grid-column:1/8; margin:0; font-size:30pt; font-weight:700; letter-spacing:-1.4px;
  line-height:.92; text-transform:uppercase; }
.meta { grid-column:9/13; text-align:right; font-size:8pt; line-height:1.5;
  text-transform:uppercase; letter-spacing:.8px; }
.meta b { display:block; font-size:11pt; letter-spacing:0; text-transform:none; }
h2 { font-size:8pt; text-transform:uppercase; letter-spacing:1.6px; font-weight:700;
  margin:0 0 var(--u); padding-bottom:4px; border-bottom:1px solid var(--ink); }
section { margin-bottom:calc(var(--u)*3); }
.kpi { grid-column:1/13; display:grid; grid-template-columns:repeat(6,1fr);
  gap:var(--u); }
.kpi > div { border-top:1px solid var(--ink); padding-top:6px; }
.kpi .l { font-size:7pt; text-transform:uppercase; letter-spacing:1px;
  color:var(--mute); }
.kpi .v { font-size:19pt; font-weight:700; letter-spacing:-1px; margin-top:2px;
  font-variant-numeric:tabular-nums; }
.kpi .acc .v { color:var(--accent); }
.col { grid-column:span 3; }
.col .n { font-size:11pt; font-weight:700; letter-spacing:-.3px; margin-bottom:6px;
  min-height:28px; }
.col .big { font-size:26pt; font-weight:700; letter-spacing:-1.6px; line-height:1; }
.col .cap { font-size:7pt; text-transform:uppercase; letter-spacing:1px;
  color:var(--mute); margin-top:2px; }
.rule { height:6px; background:var(--grey); margin:10px 0 8px; }
.rule i { display:block; height:100%; background:var(--ink); }
.kv { display:flex; justify-content:space-between; font-size:8.5pt; padding:2px 0;
  border-top:1px solid var(--grey); font-variant-numeric:tabular-nums; }
.kv span { color:var(--mute); }
.terms { grid-column:1/13; display:grid; grid-template-columns:repeat(12,1fr);
  gap:var(--u); }
.tg { grid-column:span 3; }
.tg .h { font-size:8pt; text-transform:uppercase; letter-spacing:1px; font-weight:700;
  border-bottom:1px solid var(--ink); padding-bottom:3px; margin-bottom:4px; }
.tg ul { margin:0; padding:0; list-style:none; font-size:8.5pt; }
.tg li { display:flex; justify-content:space-between; gap:6px; padding:2px 0; }
.tg li em { font-style:normal; color:var(--mute); font-variant-numeric:tabular-nums; }
table { width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }
th { font-size:7pt; text-transform:uppercase; letter-spacing:1px; text-align:right;
  padding:0 6px 5px; border-bottom:1px solid var(--ink); font-weight:700; }
th:first-child, td:first-child { text-align:left; }
td { text-align:right; padding:6px; border-bottom:1px solid var(--grey); font-size:9pt; }
tfoot td { border-top:2px solid var(--ink); border-bottom:none; font-weight:700; }
.foot { font-size:7pt; color:var(--mute); text-transform:uppercase; letter-spacing:.8px;
  border-top:1px solid var(--ink); padding-top:6px; }
'''
    kpi = ''.join(
        f'<div class="{"acc" if l in ("Заявки","Цена заявки") else ""}">'
        f'<div class="l">{l}</div><div class="v">{v}</div></div>' for l, v in KPI)
    cols = ''.join(f'''<div class="col"><div class="n">{n}</div>
      <div class="big">{cpa}</div><div class="cap">за заявку</div>
      <div class="rule"><i style="width:{c/MAXCOST*100:.0f}%"></i></div>
      <div class="kv"><span>Расход</span><b>{ru(c)} $</b></div>
      <div class="kv"><span>Заявки</span><b>{v}</b></div>
      <div class="kv"><span>Клики</span><b>{k} · {cpc}</b></div></div>'''
      for n, c, k, v, cpa, cpc, _ in DAY_ROWS)
    terms = ''.join(f'''<div class="tg"><div class="h">{n}</div><ul>''' +
        ''.join(f'<li>{t}<em>{m}</em></li>' for t, m in items) + '</ul></div>'
        for n, _, items in TERMS)
    rows = ''.join(f'<tr><td>{n}</td><td>{ru(c)}</td><td>{k}</td><td>{v}</td>'
                   f'<td>{cpa}</td></tr>' for n, c, k, v, cpa, _ in WEEK)
    body = f'''<header><h1>ДАСТО<br>Google Ads</h1>
<div class="meta"><b>{DAY}</b>Аккаунт 400-166-4019<br>Отчёт за сутки</div></header>
<section class="grid"><div class="kpi">{kpi}</div></section>
<section><h2>По направлениям</h2><div class="grid">{cols}</div></section>
<section><h2>Что принесло заявки</h2><div class="terms">{terms}</div></section>
<section><h2>Итоги недели</h2><table><thead><tr><th>Направление</th>
<th>Расход, $</th><th>Клики</th><th>Заявки</th><th>Цена заявки, $</th></tr></thead>
<tbody>{rows}</tbody><tfoot><tr><td>Итого</td><td>{WTOT[0]}</td><td>{WTOT[1]}</td>
<td>{WTOT[2]}</td><td>{WTOT[3]}</td></tr></tfoot></table></section>
<div class="foot">{NOTE}</div>'''
    return SHELL.format(css=css, body=body, margin='12mm',
        font='https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap')


# ─────────────────────────── 2. Executive Dashboard ───────────────────────────
def executive():
    css = '''
:root { --ink:#0f172a; --mute:#64748b; --line:#dbe3ec; --soft:#f1f5f9;
  --nav:#132337; --accent:#1d6ff2; --good:#15803d; }
body { margin:0; color:var(--ink); background:#eef2f7;
  font:9.5pt/1.4 "IBM Plex Sans",Helvetica,Arial,sans-serif; }
.bar { background:var(--nav); color:#fff; padding:12px 16px; display:flex;
  justify-content:space-between; align-items:center; border-radius:10px 10px 0 0; }
.bar h1 { margin:0; font-size:14pt; font-weight:600; letter-spacing:-.3px; }
.bar .s { font-size:8pt; opacity:.65; margin-top:2px; }
.bar .r { text-align:right; font-size:8pt; opacity:.8; }
.bar .r b { display:block; font-size:11pt; opacity:1; }
.sheet { background:#fff; border:1px solid var(--line); border-top:none;
  border-radius:0 0 10px 10px; padding:16px; }
h2 { font-size:8pt; text-transform:uppercase; letter-spacing:1px; color:var(--mute);
  font-weight:600; margin:0 0 9px; }
section { margin-bottom:18px; }
.kpi { display:flex; gap:9px; }
.kpi > div { flex:1; background:#fff; border:1px solid var(--line); border-radius:8px;
  border-left:4px solid var(--line); padding:9px 11px;
  box-shadow:0 1px 2px rgba(15,23,42,.05); }
.kpi .l { font-size:7.5pt; color:var(--mute); text-transform:uppercase;
  letter-spacing:.6px; }
.kpi .v { font-size:17pt; font-weight:600; letter-spacing:-.8px; margin-top:2px;
  font-variant-numeric:tabular-nums; }
.kpi .hi { border-left-color:var(--accent); }
.kpi .hi .v { color:var(--accent); }
.cards { display:flex; gap:9px; }
.card { flex:1; border:1px solid var(--line); border-left:4px solid var(--c);
  border-radius:8px; padding:9px 11px; box-shadow:0 1px 2px rgba(15,23,42,.05); }
.card .n { font-weight:600; font-size:9.5pt; min-height:26px; }
.card .v { font-size:16pt; font-weight:600; color:var(--c); letter-spacing:-.7px;
  font-variant-numeric:tabular-nums; }
.card .c { font-size:7.5pt; color:var(--mute); text-transform:uppercase;
  letter-spacing:.6px; }
.spark { height:5px; background:var(--soft); border-radius:3px; margin:8px 0 7px;
  overflow:hidden; }
.spark i { display:block; height:100%; background:var(--c); }
.kv { display:flex; justify-content:space-between; font-size:8.5pt; padding:2px 0;
  font-variant-numeric:tabular-nums; }
.kv span { color:var(--mute); }
.tgrid { display:flex; flex-wrap:wrap; gap:9px; }
.tg { flex:1 1 47%; border:1px solid var(--line); border-radius:8px; overflow:hidden; }
.tg .h { background:var(--soft); border-left:4px solid var(--c); padding:5px 9px;
  font-weight:600; font-size:8.5pt; }
.tg ul { margin:0; padding:6px 9px; list-style:none; font-size:8.5pt; }
.tg li { display:flex; justify-content:space-between; padding:2px 0; }
.tg li em { font-style:normal; color:var(--mute); font-variant-numeric:tabular-nums; }
table { width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }
th { font-size:7.5pt; text-transform:uppercase; letter-spacing:.6px; color:var(--mute);
  text-align:right; padding:0 8px 6px; border-bottom:1px solid var(--line);
  font-weight:600; }
th:first-child, td:first-child { text-align:left; }
td { text-align:right; padding:6px 8px; border-bottom:1px solid var(--soft); }
tbody tr:nth-child(odd) { background:#fafcfe; }
.pill { display:inline-block; width:38px; height:5px; border-radius:3px;
  background:var(--soft); margin-right:7px; vertical-align:middle; overflow:hidden; }
.pill i { display:block; height:100%; background:var(--c); }
.good { color:var(--good); font-weight:600; }
tfoot td { font-weight:700; border-top:2px solid var(--ink); border-bottom:none; }
.foot { font-size:7.5pt; color:var(--mute); margin-top:10px; }
'''
    kpi = ''.join(f'<div class="{"hi" if l in ("Заявки","Цена заявки") else ""}">'
                  f'<div class="l">{l}</div><div class="v">{v}</div></div>'
                  for l, v in KPI)
    cards = ''.join(f'''<div class="card" style="--c:{col}"><div class="n">{n}</div>
      <div class="v">{cpa}</div><div class="c">за заявку</div>
      <div class="spark"><i style="width:{c/MAXCOST*100:.0f}%"></i></div>
      <div class="kv"><span>Расход</span><b>{ru(c)} $</b></div>
      <div class="kv"><span>Заявки</span><b>{v}</b></div>
      <div class="kv"><span>Клики · клик</span><b>{k} · {cpc}</b></div></div>'''
      for n, c, k, v, cpa, cpc, col in DAY_ROWS)
    terms = ''.join(f'<div class="tg" style="--c:{col}"><div class="h">{n}</div><ul>' +
        ''.join(f'<li>{t}<em>{m}</em></li>' for t, m in items) + '</ul></div>'
        for n, col, items in TERMS)
    rows = ''.join(
        f'<tr style="--c:{col}"><td>{n}</td>'
        f'<td><div class="pill"><i style="width:{c/WMAXC*100:.0f}%"></i></div>{ru(c)}</td>'
        f'<td>{k}</td>'
        f'<td><div class="pill"><i style="width:{(v/WMAXV*100) if WMAXV else 0:.0f}%"></i></div>{v}</td>'
        f'<td class="{"good" if cpa!="—" and float(cpa.replace(",","."))<3 else ""}">{cpa}</td></tr>'
        for n, c, k, v, cpa, col in WEEK)
    body = f'''<div class="bar"><div><h1>ДАСТО — СТО</h1>
<div class="s">Google Ads · ежедневная сводка</div></div>
<div class="r"><b>{DAY}</b>аккаунт 400-166-4019</div></div>
<div class="sheet">
<section><div class="kpi">{kpi}</div></section>
<section><h2>По направлениям · вчера</h2><div class="cards">{cards}</div></section>
<section><h2>Что принесло заявки</h2><div class="tgrid">{terms}</div></section>
<section><h2>Итоги недели</h2><table><thead><tr><th>Направление</th><th>Расход, $</th>
<th>Клики</th><th>Заявки</th><th>Цена заявки, $</th></tr></thead><tbody>{rows}</tbody>
<tfoot><tr><td>Итого</td><td>{WTOT[0]}</td><td>{WTOT[1]}</td><td>{WTOT[2]}</td>
<td>{WTOT[3]}</td></tr></tfoot></table></section>
<div class="foot">{NOTE}</div></div>'''
    return SHELL.format(css=css, body=body, margin='9mm',
        font='https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap')


# ─────────────────────────── 3. Bento Box Grid ────────────────────────────────
def bento():
    css = '''
:root { --page:#f3f4f7; --card:#fff; --ink:#111827; --mute:#6b7280; --soft:#f3f4f6;
  --accent:#4f46e5; --gap:10px; --r:20px; }
body { margin:0; background:var(--page); color:var(--ink);
  font:9.5pt/1.4 "Plus Jakarta Sans",Helvetica,Arial,sans-serif; }
.b { background:var(--card); border-radius:var(--r); padding:14px 16px;
  box-shadow:0 1px 3px rgba(17,24,39,.06); }
.wrap { display:grid; grid-template-columns:repeat(6,1fr); gap:var(--gap); }
.span6 { grid-column:span 6; } .span3 { grid-column:span 3; }
.span2 { grid-column:span 2; } .span4 { grid-column:span 4; }
.hero { grid-column:span 2; background:linear-gradient(140deg,#4f46e5,#7c3aed);
  color:#fff; }
.hero .v { font-size:30pt; font-weight:800; letter-spacing:-2px; line-height:1; }
.hero .l { font-size:8pt; opacity:.8; text-transform:uppercase; letter-spacing:1px; }
.hd { display:flex; align-items:center; justify-content:space-between; }
.hd h1 { margin:0; font-size:17pt; font-weight:800; letter-spacing:-.7px; }
.hd .s { font-size:8pt; color:var(--mute); margin-top:2px; }
.hd .d { text-align:right; font-size:8pt; color:var(--mute); }
.hd .d b { display:block; font-size:11pt; color:var(--ink); }
.m .v { font-size:19pt; font-weight:800; letter-spacing:-1px;
  font-variant-numeric:tabular-nums; }
.m .l { font-size:7.5pt; color:var(--mute); text-transform:uppercase;
  letter-spacing:.8px; margin-top:2px; }
h2 { font-size:8pt; text-transform:uppercase; letter-spacing:1px; color:var(--mute);
  font-weight:700; margin:0 0 10px; }
.chip { display:inline-block; background:var(--c); color:#fff; border-radius:99px;
  font-size:7.5pt; font-weight:700; padding:2px 8px; }
.nm { font-weight:700; font-size:10pt; margin:8px 0 2px; letter-spacing:-.2px; }
.cpa { font-size:21pt; font-weight:800; color:var(--c); letter-spacing:-1.2px;
  font-variant-numeric:tabular-nums; }
.cap { font-size:7.5pt; color:var(--mute); }
.track { height:6px; border-radius:99px; background:var(--soft); margin:9px 0 7px;
  overflow:hidden; }
.track i { display:block; height:100%; background:var(--c); border-radius:99px; }
.kv { display:flex; justify-content:space-between; font-size:8.5pt; padding:2px 0;
  font-variant-numeric:tabular-nums; }
.kv span { color:var(--mute); }
.tl { margin:0; padding:0; list-style:none; font-size:8.5pt; }
.tl li { display:flex; justify-content:space-between; gap:8px; padding:3px 0;
  border-top:1px solid var(--soft); }
.tl li:first-child { border-top:none; }
.tl em { font-style:normal; color:var(--mute); font-variant-numeric:tabular-nums; }
table { width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }
th { font-size:7.5pt; text-transform:uppercase; letter-spacing:.7px; color:var(--mute);
  text-align:right; padding:0 8px 7px; font-weight:700; }
th:first-child, td:first-child { text-align:left; }
td { text-align:right; padding:6px 8px; border-top:1px solid var(--soft); }
td:first-child { font-weight:600; }
tfoot td { font-weight:800; border-top:2px solid var(--ink); }
.dot { width:8px; height:8px; border-radius:99px; background:var(--c);
  display:inline-block; margin-right:7px; }
.foot { grid-column:span 6; font-size:7.5pt; color:var(--mute); padding:0 4px; }
'''
    small = [k for k in KPI if k[0] not in ('Заявки', 'Цена заявки')]
    ms = ''.join(f'<div class="b m span2"><div class="v">{v}</div>'
                 f'<div class="l">{l}</div></div>' for l, v in small)
    cards = ''.join(f'''<div class="b span3" style="--c:{col}">
      <span class="chip">{v} заявок</span><div class="nm">{n}</div>
      <div class="cpa">{cpa}</div><div class="cap">за заявку</div>
      <div class="track"><i style="width:{c/MAXCOST*100:.0f}%"></i></div>
      <div class="kv"><span>Расход</span><b>{ru(c)} $</b></div>
      <div class="kv"><span>Клики · клик</span><b>{k} · {cpc}</b></div></div>'''
      for n, c, k, v, cpa, cpc, col in DAY_ROWS)
    terms = ''.join(f'''<div class="b span3" style="--c:{col}">
      <h2><span class="dot"></span>{n}</h2><ul class="tl">''' +
      ''.join(f'<li>{t}<em>{m}</em></li>' for t, m in items) + '</ul></div>'
      for n, col, items in TERMS)
    rows = ''.join(f'<tr><td><span class="dot" style="--c:{col}"></span>{n}</td>'
                   f'<td>{ru(c)}</td><td>{k}</td><td>{v}</td><td>{cpa}</td></tr>'
                   for n, c, k, v, cpa, col in WEEK)
    body = f'''<div class="wrap">
<div class="b span6 hd"><div><h1>ДАСТО — СТО</h1>
  <div class="s">Google Ads · отчёт за день</div></div>
  <div class="d"><b>{DAY}</b>аккаунт 400-166-4019</div></div>
<div class="b hero"><div class="l">Заявки</div><div class="v">9</div></div>
<div class="b hero" style="background:linear-gradient(140deg,#0ea5e9,#2563eb)">
  <div class="l">Цена заявки</div><div class="v">3,92&nbsp;$</div></div>
{''.join(f'<div class="b m span2"><div class="v">{v}</div><div class="l">{l}</div></div>' for l,v in KPI if l in ('Расход',))}
{''.join(f'<div class="b m span2"><div class="v">{v}</div><div class="l">{l}</div></div>' for l,v in KPI if l in ('Клики','Цена клика','CTR'))}
{cards}
{terms}
<div class="b span6"><h2>Итоги недели</h2><table><thead><tr><th>Направление</th>
<th>Расход, $</th><th>Клики</th><th>Заявки</th><th>Цена заявки, $</th></tr></thead>
<tbody>{rows}</tbody><tfoot><tr><td>Итого</td><td>{WTOT[0]}</td><td>{WTOT[1]}</td>
<td>{WTOT[2]}</td><td>{WTOT[3]}</td></tr></tfoot></table></div>
<div class="foot">{NOTE}</div></div>'''
    return SHELL.format(css=css, body=body, margin='8mm',
        font='https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap')


# ─────────────────────────── 4. Editorial / Magazine ──────────────────────────
def editorial():
    css = '''
:root { --ink:#141414; --mute:#7a7569; --rule:#d9d4c7; --paper:#fbf9f4;
  --accent:#9a2d1f; }
body { margin:0; background:var(--paper); color:var(--ink);
  font:10pt/1.5 "Source Serif 4",Georgia,serif; }
.mast { border-bottom:1px solid var(--ink); padding-bottom:10px; margin-bottom:6px; }
.mast .k { font:600 7.5pt/1 "Archivo",Helvetica,sans-serif; letter-spacing:3px;
  text-transform:uppercase; color:var(--accent); }
.mast h1 { font:700 34pt/.95 "Archivo",Helvetica,sans-serif; margin:7px 0 0;
  letter-spacing:-1.6px; }
.mast .sub { display:flex; justify-content:space-between; margin-top:8px;
  font:400 8pt/1 "Archivo",Helvetica,sans-serif; letter-spacing:1px;
  text-transform:uppercase; color:var(--mute); }
.lead { column-count:2; column-gap:22px; font-size:10pt; margin:14px 0 18px;
  border-bottom:1px solid var(--rule); padding-bottom:14px; }
.lead p { margin:0 0 7px; }
.lead p:first-child::first-letter { float:left; font:700 40pt/.8 "Archivo",sans-serif;
  margin:3px 7px 0 0; color:var(--accent); }
h2 { font:700 8pt/1 "Archivo",Helvetica,sans-serif; letter-spacing:2.4px;
  text-transform:uppercase; margin:0 0 10px; color:var(--accent); }
section { margin-bottom:20px; }
.figs { display:flex; gap:0; border-top:2px solid var(--ink);
  border-bottom:1px solid var(--ink); }
.figs > div { flex:1; padding:9px 12px; border-left:1px solid var(--rule); }
.figs > div:first-child { border-left:none; padding-left:0; }
.figs .v { font:700 20pt/1 "Archivo",sans-serif; letter-spacing:-1px;
  font-variant-numeric:tabular-nums; }
.figs .l { font:400 7pt/1 "Archivo",sans-serif; letter-spacing:1.4px;
  text-transform:uppercase; color:var(--mute); margin-top:4px; }
.figs .acc .v { color:var(--accent); }
.cols { display:flex; gap:16px; }
.cx { flex:1; }
.cx .n { font:700 11pt/1.15 "Archivo",sans-serif; letter-spacing:-.3px;
  border-bottom:1px solid var(--ink); padding-bottom:5px; min-height:32px; }
.cx .q { font:700 24pt/1 "Archivo",sans-serif; letter-spacing:-1.3px; margin-top:9px;
  color:var(--accent); font-variant-numeric:tabular-nums; }
.cx .cap { font:400 7pt/1 "Archivo",sans-serif; letter-spacing:1.2px;
  text-transform:uppercase; color:var(--mute); margin-top:3px; }
.cx dl { margin:9px 0 0; font-size:9pt; }
.cx .r { display:flex; justify-content:space-between; padding:2px 0;
  border-top:1px dotted var(--rule); font-variant-numeric:tabular-nums; }
.cx .r span { color:var(--mute); }
.pull { border-left:3px solid var(--accent); padding-left:12px; margin:0 0 14px;
  font-size:11.5pt; font-style:italic; }
.tgrid { display:flex; flex-wrap:wrap; gap:14px; }
.tg { flex:1 1 46%; }
.tg .h { font:700 8pt/1 "Archivo",sans-serif; letter-spacing:1.6px;
  text-transform:uppercase; border-bottom:1px solid var(--ink); padding-bottom:4px; }
.tg ul { margin:5px 0 0; padding:0; list-style:none; font-size:9pt; }
.tg li { display:flex; justify-content:space-between; gap:8px; padding:2px 0; }
.tg em { font-style:italic; color:var(--mute); font-variant-numeric:tabular-nums; }
table { width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }
th { font:400 7pt/1 "Archivo",sans-serif; letter-spacing:1.3px; text-transform:uppercase;
  color:var(--mute); text-align:right; padding:0 8px 6px;
  border-bottom:2px solid var(--ink); }
th:first-child, td:first-child { text-align:left; }
td { text-align:right; padding:6px 8px; border-bottom:1px solid var(--rule);
  font-size:9.5pt; }
td:first-child { font-family:"Archivo",sans-serif; font-weight:600; font-size:9pt; }
tfoot td { border-top:2px solid var(--ink); border-bottom:none; font-weight:700; }
.foot { font:400 7pt/1.4 "Archivo",sans-serif; letter-spacing:.8px; color:var(--mute);
  border-top:1px solid var(--ink); padding-top:7px; text-transform:uppercase; }
'''
    figs = ''.join(f'<div class="{"acc" if l in ("Заявки","Цена заявки") else ""}">'
                   f'<div class="v">{v}</div><div class="l">{l}</div></div>'
                   for l, v in KPI)
    cols = ''.join(f'''<div class="cx"><div class="n">{n}</div>
      <div class="q">{cpa}</div><div class="cap">за заявку</div>
      <div class="r"><span>Расход</span><b>{ru(c)} $</b></div>
      <div class="r"><span>Заявки</span><b>{v}</b></div>
      <div class="r"><span>Клики · клик</span><b>{k} · {cpc}</b></div></div>'''
      for n, c, k, v, cpa, cpc, _ in DAY_ROWS)
    terms = ''.join(f'<div class="tg"><div class="h">{n}</div><ul>' +
        ''.join(f'<li>{t}<em>{m}</em></li>' for t, m in items) + '</ul></div>'
        for n, _, items in TERMS)
    rows = ''.join(f'<tr><td>{n}</td><td>{ru(c)}</td><td>{k}</td><td>{v}</td>'
                   f'<td>{cpa}</td></tr>' for n, c, k, v, cpa, _ in WEEK)
    body = f'''<div class="mast"><div class="k">Google Ads · отчёт за сутки</div>
<h1>ДАСТО — СТО</h1>
<div class="sub"><span>{DAY}</span><span>Аккаунт 400-166-4019</span></div></div>
<div class="lead"><p>За сутки кампании израсходовали 35,25 $ и принесли девять заявок
по 3,92 $. Половину бюджета забрали общие запросы СТО — и дали самую дорогую заявку
в наборе.</p><p>Самое дешёвое направление дня — развал-схождение: 4,25 $ дали три
обращения по 1,42 $. На неделе лидируют марки авто: 31 заявка по 2,29 $.</p></div>
<section><h2>Главные цифры</h2><div class="figs">{figs}</div></section>
<section><h2>По направлениям</h2><div class="cols">{cols}</div></section>
<section><h2>Что принесло заявки</h2>
<p class="pull">Запросы с привязкой к району — уручье, первомайский — конвертируют
дешевле всего.</p><div class="tgrid">{terms}</div></section>
<section><h2>Итоги недели</h2><table><thead><tr><th>Направление</th><th>Расход, $</th>
<th>Клики</th><th>Заявки</th><th>Цена заявки, $</th></tr></thead><tbody>{rows}</tbody>
<tfoot><tr><td>Итого</td><td>{WTOT[0]}</td><td>{WTOT[1]}</td><td>{WTOT[2]}</td>
<td>{WTOT[3]}</td></tr></tfoot></table></section>
<div class="foot">{NOTE}</div>'''
    return SHELL.format(css=css, body=body, margin='13mm',
        font='https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;700&family=Source+Serif+4:ital,wght@0,400;0,600;1,400&display=swap')


# ─────────────────────────── 5. Neubrutalism ──────────────────────────────────
def neubrutal():
    css = '''
:root { --ink:#000; --paper:#fffdf5; --y:#ffdb58; --r:#ff6b6b; --t:#4ecdc4;
  --b:#4d7cfe; --p:#c4a7f5; --bw:2.5px; --off:4px; }
body { margin:0; background:var(--paper); color:var(--ink);
  font:9.5pt/1.35 "Space Grotesk",Helvetica,Arial,sans-serif; font-weight:500; }
.box { border:var(--bw) solid var(--ink); box-shadow:var(--off) var(--off) 0 var(--ink);
  background:#fff; }
.hd { display:flex; justify-content:space-between; align-items:center;
  background:var(--y); padding:12px 14px; margin-bottom:16px; }
.hd h1 { margin:0; font-size:21pt; font-weight:700; letter-spacing:-1px;
  text-transform:uppercase; }
.hd .s { font-size:8pt; font-weight:700; text-transform:uppercase;
  letter-spacing:1.4px; }
.hd .d { text-align:right; font-size:8pt; font-weight:700; text-transform:uppercase; }
.hd .d b { display:block; font-size:12pt; }
h2 { font-size:9pt; font-weight:700; text-transform:uppercase; letter-spacing:2px;
  margin:0 0 10px; display:inline-block; background:var(--ink); color:var(--paper);
  padding:3px 9px; }
section { margin-bottom:18px; }
.kpi { display:flex; gap:10px; }
.kpi > div { flex:1; padding:9px 11px; }
.kpi .l { font-size:7pt; font-weight:700; text-transform:uppercase;
  letter-spacing:1.2px; }
.kpi .v { font-size:17pt; font-weight:700; letter-spacing:-1px; margin-top:3px;
  font-variant-numeric:tabular-nums; }
.cards { display:flex; gap:10px; }
.card { flex:1; padding:10px 12px; background:var(--c); }
.card .n { font-size:10pt; font-weight:700; text-transform:uppercase;
  letter-spacing:-.2px; min-height:28px; line-height:1.1; }
.card .v { font-size:22pt; font-weight:700; letter-spacing:-1.4px; margin-top:5px;
  font-variant-numeric:tabular-nums; }
.card .cap { font-size:7pt; font-weight:700; text-transform:uppercase;
  letter-spacing:1.2px; }
.track { height:9px; border:var(--bw) solid var(--ink); background:#fff;
  margin:9px 0 8px; }
.track i { display:block; height:100%; background:var(--ink); }
.kv { display:flex; justify-content:space-between; font-size:8.5pt; padding:2px 0;
  font-weight:600; font-variant-numeric:tabular-nums; border-top:1.5px solid var(--ink); }
.tgrid { display:flex; flex-wrap:wrap; gap:10px; }
.tg { flex:1 1 47%; padding:0; overflow:hidden; }
.tg .h { background:var(--c); border-bottom:var(--bw) solid var(--ink);
  padding:5px 10px; font-size:8.5pt; font-weight:700; text-transform:uppercase;
  letter-spacing:1px; display:flex; justify-content:space-between; }
.tg ul { margin:0; padding:7px 10px; list-style:none; font-size:8.5pt; }
.tg li { display:flex; justify-content:space-between; gap:8px; padding:2px 0;
  font-weight:500; }
.tg em { font-style:normal; font-weight:700; font-variant-numeric:tabular-nums; }
.tbl { padding:12px 14px; }
table { width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }
th { font-size:7pt; font-weight:700; text-transform:uppercase; letter-spacing:1.2px;
  text-align:right; padding:0 8px 6px; border-bottom:var(--bw) solid var(--ink); }
th:first-child, td:first-child { text-align:left; }
td { text-align:right; padding:6px 8px; border-bottom:1.5px solid var(--ink);
  font-weight:600; font-size:9pt; }
tfoot td { border-top:var(--bw) solid var(--ink); border-bottom:none;
  font-weight:700; background:var(--y); }
.sq { width:10px; height:10px; border:2px solid var(--ink); background:var(--c);
  display:inline-block; margin-right:8px; }
.foot { font-size:7.5pt; font-weight:700; text-transform:uppercase; letter-spacing:1px;
  border-top:var(--bw) solid var(--ink); padding-top:7px; }
'''
    tones = ['#fff', 'var(--t)', 'var(--y)', '#fff', 'var(--p)', '#fff']
    kpi = ''.join(f'<div class="box" style="background:{tones[i]}">'
                  f'<div class="l">{l}</div><div class="v">{v}</div></div>'
                  for i, (l, v) in enumerate(KPI))
    fills = ['var(--b)', 'var(--r)', 'var(--t)', 'var(--p)']
    cards = ''.join(f'''<div class="card box" style="--c:{fills[i]}">
      <div class="n">{n}</div><div class="v">{cpa}</div>
      <div class="cap">за заявку</div>
      <div class="track"><i style="width:{c/MAXCOST*100:.0f}%"></i></div>
      <div class="kv"><span>Расход</span><b>{ru(c)} $</b></div>
      <div class="kv"><span>Заявки</span><b>{v}</b></div>
      <div class="kv"><span>Клики</span><b>{k} · {cpc}</b></div></div>'''
      for i, (n, c, k, v, cpa, cpc, _) in enumerate(DAY_ROWS))
    tf = ['var(--r)', 'var(--b)', 'var(--t)', 'var(--p)']
    terms = ''.join(f'<div class="tg box" style="--c:{tf[i]}"><div class="h">{n}'
                    f'<span>{len(items)}</span></div><ul>' +
        ''.join(f'<li>{t}<em>{m}</em></li>' for t, m in items) + '</ul></div>'
        for i, (n, _, items) in enumerate(TERMS))
    sq = ['var(--p)', 'var(--b)', 'var(--t)', 'var(--r)', '#fff']
    rows = ''.join(f'<tr><td><span class="sq" style="--c:{sq[i]}"></span>{n}</td>'
                   f'<td>{ru(c)}</td><td>{k}</td><td>{v}</td><td>{cpa}</td></tr>'
                   for i, (n, c, k, v, cpa, _) in enumerate(WEEK))
    body = f'''<div class="hd box"><div><h1>ДАСТО — СТО</h1>
<div class="s">Google Ads · отчёт за день</div></div>
<div class="d"><b>{DAY}</b>400-166-4019</div></div>
<section><div class="kpi">{kpi}</div></section>
<section><h2>По направлениям</h2><div class="cards">{cards}</div></section>
<section><h2>Что принесло заявки</h2><div class="tgrid">{terms}</div></section>
<section><h2>Итоги недели</h2><div class="box tbl"><table><thead><tr>
<th>Направление</th><th>Расход, $</th><th>Клики</th><th>Заявки</th>
<th>Цена заявки, $</th></tr></thead><tbody>{rows}</tbody>
<tfoot><tr><td>Итого</td><td>{WTOT[0]}</td><td>{WTOT[1]}</td><td>{WTOT[2]}</td>
<td>{WTOT[3]}</td></tr></tfoot></table></div></section>
<div class="foot">{NOTE}</div>'''
    return SHELL.format(css=css, body=body, margin='10mm',
        font='https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&display=swap')


VARIANTS = [('1-swiss', swiss), ('2-executive', executive), ('3-bento', bento),
            ('4-editorial', editorial), ('5-neubrutal', neubrutal)]

if __name__ == '__main__':
    for name, fn in VARIANTS:
        h = OUT / f'{name}.html'
        h.write_text(fn(), encoding='utf-8')
        subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={OUT / (name + ".pdf")}', h.as_uri()],
                       check=True, capture_output=True)
        subprocess.run([CHROME, '--headless', '--disable-gpu', '--window-size=1000,1300',
                        '--virtual-time-budget=3000',
                        f'--screenshot={OUT / (name + ".png")}', h.as_uri()],
                       check=True, capture_output=True)
        print(name, 'ok')
