#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Утренний отчёт по аккаунту ДАСТО - СТО: вчерашний день + 7 дней, PDF на рабочий стол."""
import json, urllib.request, urllib.parse, subprocess, datetime, os, pathlib

CUST = '4001664019'
KEYS = os.path.expanduser('~/Desktop/Реклама/04_ключи/google_ads_token.json')
OUT = pathlib.Path(os.path.expanduser('~/Desktop/Реклама/dasto/otchety'))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

# как кампании называются в отчёте и каким цветом подсвечены
NAPRAVLENIYA = {
    'СТО - Общая':        ('Общие запросы СТО',  '#2563eb', '#eff6ff'),
    'СТО - По маркам':    ('Марки авто',         '#7c3aed', '#f5f3ff'),
    'Развал-схождение':   ('Развал',             '#ea580c', '#fff7ed'),
    'Регулировка фар':    ('Регулировка фар',    '#0891b2', '#ecfeff'),
    'Проточка тормозных дисков': ('Проточка дисков', '#64748b', '#f8fafc'),
    'Ремонт подвески':    ('Подвеска',           '#64748b', '#f8fafc'),
    'Ремонт ДВС':         ('Двигатель',          '#64748b', '#f8fafc'),
    'Ремонт глушителя':   ('Глушитель',          '#64748b', '#f8fafc'),
}
MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля',
          'августа', 'сентября', 'октября', 'ноября', 'декабря']


def ru(s):
    return str(s).replace('.', ',')


def money(v, suf=''):
    return ru(f'{v:.2f}') + suf


def nd(v, fmt='{:.2f}', suf=''):
    return ru(fmt.format(v)) + suf if v is not None else '—'


def napr(name):
    return NAPRAVLENIYA.get(name, (name, '#64748b', '#f8fafc'))


def token():
    k = json.load(open(KEYS))
    d = urllib.parse.urlencode({
        'client_id': k['client_id'], 'client_secret': k['client_secret'],
        'refresh_token': k['refresh_token'], 'grant_type': 'refresh_token'}).encode()
    return json.load(urllib.request.urlopen(
        urllib.request.Request(k['token_uri'], data=d)))['access_token']


def gaql(at, query):
    req = urllib.request.Request(
        f'https://googleads.googleapis.com/v26/customers/{CUST}/googleAds:searchStream',
        data=json.dumps({'query': query}).encode(),
        headers={'Authorization': f'Bearer {at}', 'Content-Type': 'application/json'})
    rows = []
    for batch in json.load(urllib.request.urlopen(req)):
        rows.extend(batch.get('results', []))
    return rows


def m(r, key, cast=float):
    return cast(r.get('metrics', {}).get(key, 0) or 0)


def campaigns(at, period):
    rows = gaql(at, f'''SELECT campaign.name, metrics.impressions, metrics.clicks,
        metrics.cost_micros, metrics.conversions
        FROM campaign WHERE segments.date DURING {period}''')
    out = []
    for r in rows:
        imp, cost = m(r, 'impressions', int), m(r, 'costMicros') / 1e6
        if imp == 0 and cost == 0:
            continue
        label, color, bg = napr(r['campaign']['name'])
        out.append({'label': label, 'color': color, 'bg': bg, 'imp': imp,
                    'clicks': m(r, 'clicks', int), 'cost': cost,
                    'conv': m(r, 'conversions')})
    for r in out:
        r['cpa'] = r['cost'] / r['conv'] if r['conv'] else None
        r['cpc'] = r['cost'] / r['clicks'] if r['clicks'] else None
    return sorted(out, key=lambda x: -x['conv'])


def totals(rows):
    t = {k: sum(r[k] for r in rows) for k in ('imp', 'clicks', 'cost', 'conv')}
    t['cpc'] = t['cost'] / t['clicks'] if t['clicks'] else None
    t['ctr'] = t['clicks'] / t['imp'] * 100 if t['imp'] else None
    t['cpa'] = t['cost'] / t['conv'] if t['conv'] else None
    return t


def terms_by_napr(at):
    rows = gaql(at, '''SELECT search_term_view.search_term, campaign.name,
        metrics.clicks, metrics.cost_micros, metrics.conversions
        FROM search_term_view WHERE segments.date DURING YESTERDAY AND metrics.conversions > 0''')
    groups = {}
    for r in rows:
        label, color, bg = napr(r['campaign']['name'])
        groups.setdefault(label, {'color': color, 'bg': bg, 'items': []})['items'].append(
            {'term': r['searchTermView']['searchTerm'],
             'cost': m(r, 'costMicros') / 1e6, 'conv': m(r, 'conversions')})
    for g in groups.values():
        g['items'].sort(key=lambda x: -x['conv'])
        g['conv'] = sum(i['conv'] for i in g['items'])
    return dict(sorted(groups.items(), key=lambda kv: -kv[1]['conv']))


def daily(at):
    rows = gaql(at, '''SELECT segments.date, metrics.cost_micros, metrics.clicks,
        metrics.conversions FROM campaign WHERE segments.date DURING LAST_7_DAYS''')
    agg = {}
    for r in rows:
        d = r['segments']['date']
        a = agg.setdefault(d, {'cost': 0.0, 'clicks': 0, 'conv': 0.0})
        a['cost'] += m(r, 'costMicros') / 1e6
        a['clicks'] += m(r, 'clicks', int)
        a['conv'] += m(r, 'conversions')
    return [dict(date=d, **v) for d, v in sorted(agg.items())]


def kpi(value, label, sub='', tone=''):
    s = f'<div class="sub">{sub}</div>' if sub else ''
    return (f'<div class="tile {tone}"><div class="l">{label}</div>'
            f'<div class="v">{value}</div>{s}</div>')


def chart(days):
    """Линия расхода и столбцы заявок по дням, вектор без JS."""
    if not days:
        return ''
    W, H = 690, 150
    PL, PR, PT, PB = 34, 30, 12, 22
    iw, ih = W - PL - PR, H - PT - PB
    n = len(days)
    cmax = max(max(d['cost'] for d in days), 1) * 1.15
    vmax = max(max(d['conv'] for d in days), 1) * 1.15
    step = iw / n
    cx = lambda i: PL + step * (i + .5)
    cy = lambda v: PT + ih - v / cmax * ih

    grid = ''.join(
        f'<line class="g" x1="{PL}" y1="{PT + ih * k / 3:.1f}" x2="{W - PR}" y2="{PT + ih * k / 3:.1f}"/>'
        f'<text class="ax" x="{PL - 6}" y="{PT + ih * k / 3 + 3:.1f}" text-anchor="end">'
        f'{ru(f"{cmax * (3 - k) / 3:.0f}")}</text>' for k in range(4))

    bw = step * .34
    bars = ''.join(
        f'<rect class="bar" x="{cx(i) - bw / 2:.1f}" '
        f'y="{PT + ih - d["conv"] / vmax * ih:.1f}" width="{bw:.1f}" '
        f'height="{d["conv"] / vmax * ih:.1f}" rx="2"/>' for i, d in enumerate(days))

    pts = ' '.join(f'{cx(i):.1f},{cy(d["cost"]):.1f}' for i, d in enumerate(days))
    area = (f'<polygon class="area" points="{PL + step * .5:.1f},{PT + ih} {pts} '
            f'{cx(n - 1):.1f},{PT + ih}"/>')
    dots = ''.join(f'<circle class="pt" cx="{cx(i):.1f}" cy="{cy(d["cost"]):.1f}" r="2.6"/>'
                   for i, d in enumerate(days))
    labs = ''.join(
        f'<text class="ax" x="{cx(i):.1f}" y="{H - 6}" text-anchor="middle">'
        f'{int(d["date"][8:10])}.{int(d["date"][5:7]):02d}</text>'
        for i, d in enumerate(days))

    return f'''<div class="chart">
  <div class="legend"><span class="lg line">Расход, $</span><span class="lg bars">Заявки</span></div>
  <svg viewBox="0 0 {W} {H}" width="100%">{grid}{bars}{area}
  <polyline class="ln" points="{pts}"/>{dots}{labs}</svg>
</div>'''


def napr_card(r, maxcost):
    share = r['cost'] / maxcost * 100 if maxcost else 0
    return f'''<div class="card" style="--c:{r['color']};--bg:{r['bg']}">
  <div class="head"><span class="ttl">{r['label']}</span></div>
  <div class="cpa">{nd(r['cpa'], suf=' $')}<span>за заявку</span></div>
  <div class="bar"><i style="width:{share:.0f}%"></i></div>
  <div class="row"><span>Расход</span><b>{money(r['cost'], ' $')}</b></div>
  <div class="row"><span>Заявки</span><b>{r['conv']:.0f}</b></div>
  <div class="row"><span>Клики · клик</span><b>{r['clicks']} · {nd(r['cpc'], suf=' $')}</b></div>
</div>'''


def week_row(r, maxconv, maxcost):
    cs = r['conv'] / maxconv * 100 if maxconv else 0
    ms = r['cost'] / maxcost * 100 if maxcost else 0
    return f'''<tr style="--c:{r['color']}">
    <td class="n"><span class="dot sm"></span>{r['label']}</td>
    <td><div class="mini soft"><i style="width:{ms:.0f}%"></i></div>{money(r['cost'])}</td>
    <td>{r['clicks']}</td>
    <td><div class="mini"><i style="width:{cs:.0f}%"></i></div>{r['conv']:.0f}</td>
    <td class="{'good' if r['cpa'] and r['cpa'] < 3 else ''}">{nd(r['cpa'])}</td></tr>'''


def terms_block(groups):
    if not groups:
        return '<div class="empty">Конверсий по поисковым запросам за день нет</div>'
    out = ''
    for label, g in groups.items():
        items = ''.join(
            f'''<li><span class="t">{i['term']}</span>
            <span class="c">{ru(f"{i['conv']:.1f}")}</span>
            <span class="m">{money(i['cost'], ' $')}</span></li>''' for i in g['items'])
        out += f'''<div class="tgroup" style="--c:{g['color']};--bg:{g['bg']}">
          <div class="th"><span class="dot"></span>{label}
          <b>{g['conv']:.0f}</b></div><ul>{items}</ul></div>'''
    return f'<div class="tgrid">{out}</div>'


def html(day, rows, t, week, wt, groups, days):
    maxcost = max((r['cost'] for r in rows), default=0)
    wmaxconv = max((r['conv'] for r in week), default=0)
    wmaxcost = max((r['cost'] for r in week), default=0)
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<style>
:root {{
  /* primitive */
  --ink-900:#0b1220; --ink-700:#334155; --ink-500:#64748b; --ink-300:#94a3b8;
  --line:#e6ebf2; --line-soft:#f1f5f9; --paper:#ffffff; --wash:#f8fafc;
  --brand-600:#2563eb; --brand-050:#eff6ff; --brand-200:#bfdbfe;
  --good-700:#047857;
  /* semantic */
  --fg:var(--ink-900); --fg-muted:var(--ink-500); --fg-faint:var(--ink-300);
  --bg:var(--paper); --border:var(--line); --accent:var(--brand-600);
  /* scale */
  --s1:3px; --s2:6px; --s3:9px; --s4:13px; --s5:18px; --s6:26px;
  --r-sm:7px; --r-md:10px;
  --t-cap:7.4pt; --t-sm:8.8pt; --t-md:9.6pt; --t-lg:13pt; --t-xl:16.5pt; --t-2xl:21pt;
}}
@page {{ size: A4; margin: 10mm 11mm; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; background:var(--bg); color:var(--fg);
  font:var(--t-md)/1.42 -apple-system,"Helvetica Neue",Arial,sans-serif;
  -webkit-font-smoothing: antialiased; }}
b, strong {{ font-weight:650; }}

/* header */
.top {{ display:flex; align-items:flex-end; justify-content:space-between;
  padding-bottom:var(--s3); margin-bottom:var(--s5);
  border-bottom:2px solid var(--fg); }}
.brand {{ display:flex; align-items:center; gap:var(--s3); }}
.mark {{ width:24px; height:24px; border-radius:6px; flex:none;
  background:linear-gradient(135deg,var(--brand-600),#7c3aed); }}
h1 {{ font-size:var(--t-xl); margin:0; letter-spacing:-.5px; line-height:1; }}
.sub1 {{ font-size:var(--t-cap); color:var(--fg-muted); letter-spacing:.6px;
  text-transform:uppercase; margin-top:3px; }}
.date {{ text-align:right; }}
.date .d {{ font-size:var(--t-md); font-weight:650; }}
.date .w {{ font-size:var(--t-cap); color:var(--fg-muted); }}

/* section titles */
h2 {{ font-size:var(--t-cap); text-transform:uppercase; letter-spacing:.9px;
  color:var(--fg-muted); font-weight:650; margin:0 0 var(--s3);
  display:flex; align-items:center; gap:var(--s3); }}
h2::after {{ content:""; flex:1; height:1px; background:var(--line); }}
section {{ margin-bottom:var(--s5); }}

/* kpi */
.kpi {{ display:flex; gap:var(--s2); }}
.tile {{ flex:1; border:1px solid var(--border); border-radius:var(--r-md);
  padding:var(--s3) var(--s4) var(--s4); background:var(--wash); }}
.tile .l {{ font-size:var(--t-cap); color:var(--fg-muted); text-transform:uppercase;
  letter-spacing:.6px; }}
.tile .v {{ font-size:var(--t-lg); font-weight:700; letter-spacing:-.6px;
  margin-top:var(--s1); font-variant-numeric:tabular-nums; }}
.tile .sub {{ font-size:var(--t-cap); color:var(--fg-faint); margin-top:1px; }}
.tile.hero {{ background:var(--brand-050); border-color:var(--brand-200); }}
.tile.hero .v {{ color:var(--brand-600); font-size:var(--t-2xl); }}

/* chart */
.chart {{ border:1px solid var(--border); border-radius:var(--r-md);
  padding:var(--s3) var(--s4) var(--s2); }}
.legend {{ display:flex; gap:var(--s5); font-size:var(--t-cap);
  color:var(--fg-muted); margin-bottom:var(--s1); }}
.lg {{ display:flex; align-items:center; gap:5px; }}
.lg::before {{ content:""; width:14px; height:3px; border-radius:2px;
  background:var(--brand-600); }}
.lg.bars::before {{ width:7px; height:9px; border-radius:2px; background:#c7d2fe; }}
svg .g {{ stroke:var(--line-soft); stroke-width:1; }}
svg .ax {{ fill:var(--fg-faint); font-size:7px;
  font-family:-apple-system,Arial,sans-serif; }}
svg .bar {{ fill:#c7d2fe; }}
svg .area {{ fill:var(--brand-600); opacity:.07; }}
svg .ln {{ fill:none; stroke:var(--brand-600); stroke-width:2;
  stroke-linejoin:round; stroke-linecap:round; }}
svg .pt {{ fill:var(--paper); stroke:var(--brand-600); stroke-width:1.8; }}

/* направления */
.cards {{ display:flex; gap:var(--s2); }}
.card {{ flex:1; border:1px solid var(--border); border-radius:var(--r-md);
  padding:var(--s3) var(--s4) var(--s4); background:var(--bg);
  position:relative; overflow:hidden; }}
.card::before {{ content:""; position:absolute; inset:0 0 auto 0; height:3px;
  background:var(--c); }}
.head {{ min-height:26px; margin:var(--s1) 0 var(--s2); }}
.ttl {{ font-weight:650; font-size:var(--t-md); letter-spacing:-.2px;
  line-height:1.15; }}
.cpa {{ font-size:var(--t-lg); font-weight:700; color:var(--c);
  letter-spacing:-.5px; font-variant-numeric:tabular-nums; }}
.cpa span {{ font-size:var(--t-cap); font-weight:500; color:var(--fg-muted);
  margin-left:4px; letter-spacing:0; }}
.bar {{ height:3px; border-radius:2px; background:var(--line-soft);
  overflow:hidden; margin:var(--s2) 0 var(--s3); }}
.bar i {{ display:block; height:100%; background:var(--c); }}
.row {{ display:flex; justify-content:space-between; align-items:baseline;
  font-size:var(--t-sm); padding:2px 0; }}
.row span {{ color:var(--fg-muted); }}
.row b {{ font-variant-numeric:tabular-nums; }}

/* запросы */
.tgrid {{ display:flex; flex-wrap:wrap; gap:var(--s2); }}
.tgroup {{ flex:1 1 47%; border:1px solid var(--border);
  border-left:3px solid var(--c); border-radius:var(--r-sm);
  background:var(--bg); padding:var(--s3) var(--s4); }}
.th {{ display:flex; align-items:center; gap:var(--s2); font-weight:650;
  font-size:var(--t-sm); margin-bottom:var(--s2);
  padding-bottom:var(--s2); border-bottom:1px solid var(--line-soft); }}
.th b {{ margin-left:auto; color:var(--c); font-variant-numeric:tabular-nums; }}
.tgroup ul {{ margin:0; padding:0; list-style:none; }}
.tgroup li {{ display:flex; align-items:baseline; gap:var(--s2);
  font-size:var(--t-sm); padding:2.5px 0; }}
.tgroup .t {{ flex:1; }}
.tgroup .c {{ font-weight:650; color:var(--c); font-variant-numeric:tabular-nums; }}
.tgroup .m {{ color:var(--fg-muted); font-variant-numeric:tabular-nums;
  width:40px; text-align:right; }}
.dot {{ width:7px; height:7px; border-radius:50%; background:var(--c);
  display:inline-block; flex:none; }}
.dot.sm {{ width:6px; height:6px; margin-right:var(--s2); }}

/* таблица */
table {{ width:100%; border-collapse:collapse; }}
th {{ text-align:right; font-size:var(--t-cap); color:var(--fg-muted);
  font-weight:550; padding:0 var(--s2) var(--s2); letter-spacing:.5px;
  border-bottom:1px solid var(--border); text-transform:uppercase; }}
th:first-child, td.n {{ text-align:left; }}
td {{ text-align:right; padding:var(--s2) var(--s2);
  border-bottom:1px solid var(--line-soft); font-variant-numeric:tabular-nums; }}
td.n {{ font-weight:550; }}
.mini {{ display:inline-block; width:40px; height:4px; border-radius:2px;
  background:var(--line-soft); margin-right:var(--s2); vertical-align:middle;
  overflow:hidden; }}
.mini i {{ display:block; height:100%; background:var(--c); }}
.mini.soft i {{ opacity:.35; }}
.good {{ color:var(--good-700); font-weight:650; }}
tfoot td {{ font-weight:700; border-top:1.5px solid var(--fg); border-bottom:none; }}

.empty {{ color:var(--fg-faint); font-size:var(--t-sm);
  border:1px dashed var(--border); border-radius:var(--r-sm); padding:var(--s4); }}
.foot {{ color:var(--fg-faint); font-size:var(--t-cap); margin-top:var(--s4);
  border-top:1px solid var(--line-soft); padding-top:var(--s2); }}
</style></head><body>

<div class="top">
  <div class="brand"><div class="mark"></div>
    <div><h1>ДАСТО — СТО</h1><div class="sub1">Google Ads · отчёт за день</div></div></div>
  <div class="date"><div class="d">{day}</div><div class="w">аккаунт 400-166-4019</div></div>
</div>

<section><div class="kpi">
  {kpi(money(t['cost'], ' $'), 'Расход')}
  {kpi(f"{t['conv']:.0f}", 'Заявки', tone='hero')}
  {kpi(nd(t['cpa'], suf=' $'), 'Цена заявки', tone='hero')}
  {kpi(f"{t['clicks']:.0f}", 'Клики')}
  {kpi(nd(t['cpc'], suf=' $'), 'Цена клика')}
  {kpi(nd(t['ctr'], '{:.1f}', '%'), 'CTR')}
</div></section>

{'<section><h2>Динамика за 7 дней</h2>' + chart(days) + '</section>' if days else ''}

<section><h2>По направлениям · вчера</h2>
<div class="cards">{''.join(napr_card(r, maxcost) for r in rows)}</div></section>

<section><h2>Что принесло заявки</h2>{terms_block(groups)}</section>

<section><h2>Итоги недели</h2>
<table><thead><tr><th>Направление</th><th>Расход, $</th><th>Клики</th>
<th>Заявки</th><th>Цена заявки, $</th></tr></thead>
<tbody>{''.join(week_row(r, wmaxconv, wmaxcost) for r in week)}</tbody>
<tfoot><tr><td class="n">Итого</td><td>{money(wt['cost'])}</td>
<td>{wt['clicks']:.0f}</td><td>{wt['conv']:.0f}</td><td>{nd(wt['cpa'])}</td></tr></tfoot>
</table></section>

<div class="foot">Конверсии доезжают до трёх суток — цифры за последние дни ещё подрастут.</div>
</body></html>'''


def main():
    at = token()
    rows, week = campaigns(at, 'YESTERDAY'), campaigns(at, 'LAST_7_DAYS')
    days = daily(at)
    t, wt = totals(rows), totals(week)
    y = datetime.date.today() - datetime.timedelta(days=1)
    day = f'{y.day} {MONTHS[y.month - 1]} {y.year}'

    OUT.mkdir(parents=True, exist_ok=True)
    h, pdf = OUT / f'dasto-{y.isoformat()}.html', OUT / f'dasto-{y.isoformat()}.pdf'
    h.write_text(html(day, rows, t, week, wt, terms_by_napr(at), days), encoding='utf-8')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={pdf}', h.as_uri()], check=True, capture_output=True)
    print(pdf)
    print(f"{day}: {money(t['cost'], ' $')}, {t['conv']:.0f} заявок"
          + (f", {nd(t['cpa'], suf=' $')} за заявку" if t['cpa'] else ''))


if __name__ == '__main__':
    main()
