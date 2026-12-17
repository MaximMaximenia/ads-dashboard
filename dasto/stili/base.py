# -*- coding: utf-8 -*-
"""Данные и общий каркас одностраничника для перебора стилей."""

DAY = '13 ноября 2026'
WEEKLABEL = '7–13 ноября 2026'

KPI_DAY = [('Расход', '35,25 $'), ('Заявки', '9'), ('Цена заявки', '3,92 $'),
           ('Клики', '67'), ('Цена клика', '0,53 $'), ('CTR', '10,0%')]
KPI_WEEK = [('Расход', '160,85 $'), ('Заявки', '61'), ('Цена заявки', '2,64 $'),
            ('Клики', '343'), ('Цена клика', '0,47 $'), ('Дней', '7')]

# имя, расход, клики, заявки, cpa, cpc
DAY_ROWS = [('Общие запросы СТО', 19.64, 29, 4, '4,91 $', '0,68 $'),
            ('Развал',             4.25, 11, 3, '1,42 $', '0,39 $'),
            ('Регулировка фар',    4.20, 11, 1, '4,20 $', '0,38 $'),
            ('Марки авто',         7.16, 16, 1, '7,16 $', '0,45 $')]
WEEK_ROWS = [('Марки авто',        71.02, 146, 31, '2,29 $', '0,49 $'),
             ('Общие запросы СТО', 50.07,  86, 15, '3,34 $', '0,58 $'),
             ('Регулировка фар',   25.77,  72,  8, '3,22 $', '0,36 $'),
             ('Развал',            13.99,  39,  7, '2,00 $', '0,36 $')]
WEEK_TABLE = WEEK_ROWS + [('Проточка дисков', 0.0, 0, 0, '—', '—')]
WTOT = ('160,85', '343', '61', '2,64')
DTOT = ('35,25', '67', '9', '3,92')
NOTE = 'Конверсии доезжают до трёх суток — последние дни ещё подрастут.'


def ru(v, f='{:.2f}'):
    return f.format(v).replace('.', ',')


def page(theme_css, font, margin, title, sub, date, kpi, cards, table, tot, extra=''):
    mx = max(r[1] for r in cards) or 1
    kpis = ''.join(
        f'<div class="t t{i+1}{" hi" if l in ("Заявки","Цена заявки") else ""}">'
        f'<div class="l">{l}</div><div class="v">{v}</div></div>'
        for i, (l, v) in enumerate(kpi))
    cds = ''.join(f'''<div class="c c{i+1}">
      <div class="n">{n}</div>
      <div class="big">{cpa}</div><div class="cap">за заявку</div>
      <div class="tr"><i style="width:{co/mx*100:.0f}%"></i></div>
      <div class="kv"><span>Расход</span><b>{ru(co)} $</b></div>
      <div class="kv"><span>Заявки</span><b>{v}</b></div>
      <div class="kv"><span>Клики · клик</span><b>{k} · {cpc}</b></div></div>'''
      for i, (n, co, k, v, cpa, cpc) in enumerate(cards))
    rows = ''.join(f'<tr class="r{i+1}"><td><span class="sq"></span>{n}</td>'
                   f'<td>{ru(co)}</td><td>{k}</td><td>{v}</td><td>{cpa}</td></tr>'
                   for i, (n, co, k, v, cpa, cpc) in enumerate(table))
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<link href="{font}" rel="stylesheet"><style>
@page {{ size:A4; margin:{margin}; }}
* {{ box-sizing:border-box; }}
{BASE}
{theme_css}
</style></head><body>
<header><div class="hl"><h1>{title}</h1><div class="s">{sub}</div></div>
<div class="hr"><b>{date}</b><span>аккаунт 400-166-4019</span></div></header>
{extra}
<section class="kpi">{kpis}</section>
<section><h2>По направлениям</h2><div class="cards">{cds}</div></section>
<section><h2>Таблица</h2><table><thead><tr><th>Направление</th><th>Расход, $</th>
<th>Клики</th><th>Заявки</th><th>Цена заявки</th></tr></thead><tbody>{rows}</tbody>
<tfoot><tr><td>Итого</td><td>{tot[0]}</td><td>{tot[1]}</td><td>{tot[2]}</td>
<td>{tot[3]} $</td></tr></tfoot></table></section>
<div class="foot">{NOTE}</div></body></html>'''


BASE = '''
body { margin:0; font-size:9.5pt; line-height:1.4; }
header { display:flex; justify-content:space-between; align-items:center; }
h1 { margin:0; }
.hr { text-align:right; }
.hr b { display:block; }
section { margin-bottom:15px; }
.kpi { display:flex; gap:8px; }
.kpi .t { flex:1; }
.kpi .v { font-variant-numeric:tabular-nums; }
.cards { display:flex; gap:8px; }
.c { flex:1; }
.big { font-variant-numeric:tabular-nums; }
.tr { overflow:hidden; }
.tr i { display:block; height:100%; }
.kv { display:flex; justify-content:space-between; padding:2px 0;
  font-variant-numeric:tabular-nums; }
table { width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }
th { text-align:right; }
th:first-child, td:first-child { text-align:left; }
td { text-align:right; }
.sq { display:inline-block; }
'''
