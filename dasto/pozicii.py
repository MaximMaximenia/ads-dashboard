#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Где мы стоим в выдаче: показы вверху и в самом верху, по направлениям."""
import json, urllib.request, urllib.parse, subprocess, os, pathlib, datetime

CUST = '4001664019'
KEYS = os.path.expanduser('~/Desktop/Реклама/04_ключи/google_ads_token.json')
OUT = pathlib.Path(os.path.expanduser('~/Desktop/Реклама/dasto/otchety'))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

NAPR = {
    'СТО - Общая':      ('Общие запросы СТО', '#2563eb'),
    'СТО - По маркам':  ('Марки авто',        '#7c3aed'),
    'Развал-схождение': ('Развал',            '#ea580c'),
    'Регулировка фар':  ('Регулировка фар',   '#0891b2'),
}
MONTHS = ['янв', 'фев', 'мар', 'апр', 'мая', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек']
FLOOR = 10.0  # Google не раскрывает значения ниже 10% — отдаёт ровно 0.1


def ru(s):
    return str(s).replace('.', ',')


def pct(v):
    return ('&lt;10%' if abs(v - FLOOR) < 0.05 else ru(f'{v:.0f}') + '%')


def token():
    k = json.load(open(KEYS))
    d = urllib.parse.urlencode({
        'client_id': k['client_id'], 'client_secret': k['client_secret'],
        'refresh_token': k['refresh_token'], 'grant_type': 'refresh_token'}).encode()
    return json.load(urllib.request.urlopen(
        urllib.request.Request(k['token_uri'], data=d)))['access_token']


def gaql(at, q):
    req = urllib.request.Request(
        f'https://googleads.googleapis.com/v26/customers/{CUST}/googleAds:searchStream',
        data=json.dumps({'query': q}).encode(),
        headers={'Authorization': f'Bearer {at}', 'Content-Type': 'application/json'})
    rows = []
    for b in json.load(urllib.request.urlopen(req)):
        rows.extend(b.get('results', []))
    return rows


def pull(at):
    rows = gaql(at, '''SELECT segments.date, campaign.name,
        metrics.search_top_impression_share, metrics.search_absolute_top_impression_share,
        metrics.search_impression_share, metrics.impressions, metrics.clicks,
        metrics.cost_micros, metrics.average_cpc
        FROM campaign WHERE segments.date DURING LAST_7_DAYS AND metrics.impressions > 0''')
    data, dates = {}, set()
    for r in rows:
        name = r['campaign']['name']
        if name not in NAPR:
            continue
        d, m = r['segments']['date'], r['metrics']
        dates.add(d)
        data.setdefault(name, {})[d] = {
            'top': float(m.get('searchTopImpressionShare', 0)) * 100,
            'abs': float(m.get('searchAbsoluteTopImpressionShare', 0)) * 100,
            'is': float(m.get('searchImpressionShare', 0)) * 100,
            'imp': int(m.get('impressions', 0)),
            'cpc': int(m.get('averageCpc', 0)) / 1e6}
    return data, sorted(dates)


def short(d):
    y, mth, day = d.split('-')
    return f'{int(day)} {MONTHS[int(mth) - 1]}'


def chart(data, dates, key, title):
    W, H = 760, 200
    PL, PR, PT, PB = 42, 14, 10, 24
    iw, ih = W - PL - PR, H - PT - PB
    step = iw / max(len(dates) - 1, 1)
    x = lambda i: PL + i * step
    y = lambda v: PT + ih - v / 100 * ih

    svg = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for v in (0, 25, 50, 75, 100):
        svg.append(f'<line x1="{PL}" y1="{y(v):.1f}" x2="{W - PR}" y2="{y(v):.1f}" '
                   f'stroke="#e2e8f0" stroke-width="1"/>')
        svg.append(f'<text x="{PL - 7}" y="{y(v) + 3.5:.1f}" text-anchor="end" '
                   f'font-size="9" fill="#94a3b8">{v}%</text>')
    for i, d in enumerate(dates):
        svg.append(f'<text x="{x(i):.1f}" y="{H - 7}" text-anchor="middle" '
                   f'font-size="9" fill="#64748b">{short(d)}</text>')
    for name, (label, color) in NAPR.items():
        seg, path = [], []
        for i, d in enumerate(dates):
            v = data.get(name, {}).get(d)
            if v is None:
                if len(seg) > 1:
                    path.append(seg)
                seg = []
            else:
                seg.append((x(i), y(v[key])))
        if len(seg) > 1:
            path.append(seg)
        for s in path:
            dd = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in s)
            svg.append(f'<path d="{dd}" fill="none" stroke="{color}" stroke-width="2.2" '
                       f'stroke-linejoin="round" stroke-linecap="round"/>')
        for i, d in enumerate(dates):
            v = data.get(name, {}).get(d)
            if v:
                svg.append(f'<circle cx="{x(i):.1f}" cy="{y(v[key]):.1f}" r="3.2" '
                           f'fill="#fff" stroke="{color}" stroke-width="2"/>')
    svg.append('</svg>')
    return ''.join(svg)


def ladder(data, dates):
    """Где оказывается объявление: самый верх / остальной верх / внизу страницы."""
    out = ''
    for name, (label, color) in NAPR.items():
        days = data.get(name, {})
        if not days:
            continue
        n = len(days)
        a = sum(v['abs'] for v in days.values()) / n
        t = sum(v['top'] for v in days.values()) / n
        rest_top = max(t - a, 0)
        bottom = max(100 - t, 0)
        out += f'''<div class="lad" style="--c:{color}">
          <div class="lh"><span class="dot"></span>{label}
            <b>{pct(a)} в самом верху</b></div>
          <div class="lbar">
            <i class="abs"  style="width:{a:.1f}%"></i>
            <i class="top"  style="width:{rest_top:.1f}%"></i>
            <i class="bot"  style="width:{bottom:.1f}%"></i>
          </div>
          <div class="lleg"><span>Самый верх {pct(a)}</span>
            <span>Остальные места вверху {ru(f'{rest_top:.0f}')}%</span>
            <span>Внизу страницы {ru(f'{bottom:.0f}')}%</span></div>
        </div>'''
    return out


def table(data):
    rows = ''
    for name, (label, color) in NAPR.items():
        days = data.get(name, {})
        if not days:
            continue
        n = len(days)
        a = sum(v['abs'] for v in days.values()) / n
        t = sum(v['top'] for v in days.values()) / n
        cpc = sum(v['cpc'] for v in days.values()) / n
        last = days[max(days)]
        rows += f'''<tr><td class="n"><span class="dot sm" style="--c:{color}"></span>{label}</td>
        <td class="{'good' if t > 55 else 'warn' if t < 35 else ''}">{ru(f'{t:.0f}')}%</td>
        <td class="{'good' if a > 30 else 'warn' if a <= FLOOR + 0.05 else ''}">{pct(a)}</td>
        <td>{pct(last['top'])}</td><td>{pct(last['abs'])}</td>
        <td>{ru(f'{cpc:.2f}')}</td></tr>'''
    return rows


def html(data, dates):
    legend = ''.join(f'<span style="--c:{c}"><i></i>{l}</span>' for l, c in NAPR.values())
    period = f'{short(dates[0])} — {short(dates[-1])}' if dates else 'нет данных'
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>
@page {{ size:A4; margin:11mm 12mm; }}
* {{ box-sizing:border-box; }}
body {{ font:10pt/1.4 -apple-system,"Helvetica Neue",Arial,sans-serif;
  color:#0f172a; background:#fff; margin:0; }}
.top {{ display:flex; align-items:baseline; justify-content:space-between;
  border-bottom:2.5px solid #0f172a; padding-bottom:7px; margin-bottom:13px; }}
h1 {{ font-size:16pt; margin:0; letter-spacing:-.4px; }}
h1 span {{ color:#2563eb; }}
.date {{ color:#64748b; font-size:9.5pt; }}
h2 {{ font-size:9pt; text-transform:uppercase; letter-spacing:.7px; color:#64748b;
  margin:0 0 7px; font-weight:650; }}
.sub {{ color:#64748b; font-size:8.5pt; margin:-3px 0 8px; }}
.legend {{ display:flex; gap:14px; margin-bottom:5px; font-size:8.5pt; color:#475569; }}
.legend span {{ display:flex; align-items:center; gap:5px; }}
.legend i {{ width:14px; height:2.5px; border-radius:2px; background:var(--c); }}
svg {{ width:100%; height:auto; display:block; margin-bottom:14px; }}
.dot {{ width:7px; height:7px; border-radius:50%; background:var(--c);
  display:inline-block; flex:none; }}
.dot.sm {{ width:6px; height:6px; margin-right:6px; }}
.lad {{ margin-bottom:10px; }}
.lh {{ display:flex; align-items:center; gap:6px; font-size:9.5pt; margin-bottom:4px; }}
.lh b {{ margin-left:auto; color:var(--c); }}
.lbar {{ display:flex; height:11px; border-radius:6px; overflow:hidden;
  border:1px solid #e2e8f0; background:#f8fafc; }}
.lbar i {{ display:block; }}
.lbar .abs {{ background:var(--c); }}
.lbar .top {{ background:var(--c); opacity:.38; }}
.lbar .bot {{ background:#f1f5f9; }}
.lleg {{ display:flex; gap:16px; font-size:8pt; color:#64748b; margin-top:3px; }}
table {{ width:100%; border-collapse:collapse; margin-top:3px; }}
th {{ text-align:right; font-size:7.5pt; color:#64748b; font-weight:550;
  padding:0 6px 5px; border-bottom:1px solid #e2e8f0; text-transform:uppercase;
  letter-spacing:.4px; }}
th:first-child, td.n {{ text-align:left; }}
td {{ text-align:right; padding:5.5px 6px; border-bottom:1px solid #f1f5f9;
  font-variant-numeric:tabular-nums; }}
td.n {{ font-weight:550; }}
.good {{ color:#047857; font-weight:650; }}
.warn {{ color:#b45309; font-weight:650; }}
.note {{ background:#fffbeb; border:1px solid #fde68a; border-radius:8px;
  padding:9px 11px; font-size:8.5pt; color:#78350f; margin-top:12px; }}
.note b {{ display:block; margin-bottom:3px; }}
</style></head><body>
<div class="top"><h1>ДАСТО <span>·</span> Место в выдаче</h1>
<div class="date">{period}</div></div>

<h2>Показы вверху страницы</h2>
<div class="sub">Доля наших показов, попавших в рекламный блок над результатами поиска</div>
<div class="legend">{legend}</div>
{chart(data, dates, 'top', 'верх')}

<h2>Показы на самой первой позиции</h2>
<div class="sub">Доля показов, где мы были первым объявлением на странице</div>
{chart(data, dates, 'abs', 'самый верх')}

<h2>Куда попадает объявление в среднем за неделю</h2>
{ladder(data, dates)}

<h2>Сводка</h2>
<table><thead><tr><th>Направление</th><th>Вверху, среднее</th><th>Самый верх, среднее</th>
<th>Вверху, посл. день</th><th>Самый верх, посл. день</th><th>Цена клика, $</th></tr></thead>
<tbody>{table(data)}</tbody></table>

<div class="note"><b>Про «место» в выдаче</b>
Средней позиции в Google Ads больше нет — её убрали в 2019 году, потому что
позиция 1 внизу страницы и позиция 1 вверху это разные вещи. Вместо неё две
метрики выше: доля показов вверху страницы и доля показов на самой первой
позиции. Значения ниже 10% Google не раскрывает и отдаёт как «&lt;10%».</div>
</body></html>'''


def main():
    at = token()
    data, dates = pull(at)
    OUT.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    h, pdf = OUT / f'pozicii-{today}.html', OUT / f'pozicii-{today}.pdf'
    h.write_text(html(data, dates), encoding='utf-8')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={pdf}', h.as_uri()], check=True, capture_output=True)
    print(pdf)


if __name__ == '__main__':
    main()
