#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""График показателей аукциона по направлениям за неделю."""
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


def ru(s):
    return str(s).replace('.', ',')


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
        metrics.search_impression_share, metrics.search_budget_lost_impression_share,
        metrics.search_rank_lost_impression_share, metrics.search_top_impression_share,
        metrics.impressions, metrics.cost_micros
        FROM campaign WHERE segments.date DURING LAST_7_DAYS AND metrics.impressions > 0''')
    data = {}
    dates = set()
    for r in rows:
        name = r['campaign']['name']
        if name not in NAPR:
            continue
        d, m = r['segments']['date'], r['metrics']
        dates.add(d)
        data.setdefault(name, {})[d] = {
            'is': float(m.get('searchImpressionShare', 0)) * 100,
            'budget': float(m.get('searchBudgetLostImpressionShare', 0)) * 100,
            'rank': float(m.get('searchRankLostImpressionShare', 0)) * 100,
            'top': float(m.get('searchTopImpressionShare', 0)) * 100,
            'imp': int(m.get('impressions', 0)),
            'cost': int(m.get('costMicros', 0)) / 1e6}
    return data, sorted(dates)


def short(d):
    y, mth, day = d.split('-')
    return f'{int(day)} {MONTHS[int(mth) - 1]}'


def lines_chart(data, dates):
    """Доля показов по дням, ломаные линии."""
    W, H = 760, 230
    PL, PR, PT, PB = 42, 14, 14, 26
    iw, ih = W - PL - PR, H - PT - PB
    step = iw / max(len(dates) - 1, 1)

    def x(i):
        return PL + i * step

    def y(v):
        return PT + ih - v / 100 * ih

    svg = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for v in (0, 25, 50, 75, 100):
        svg.append(f'<line x1="{PL}" y1="{y(v):.1f}" x2="{W - PR}" y2="{y(v):.1f}" '
                   f'stroke="#e2e8f0" stroke-width="1"/>')
        svg.append(f'<text x="{PL - 7}" y="{y(v) + 3.5:.1f}" text-anchor="end" '
                   f'font-size="9" fill="#94a3b8">{v}%</text>')
    for i, d in enumerate(dates):
        svg.append(f'<text x="{x(i):.1f}" y="{H - 8}" text-anchor="middle" '
                   f'font-size="9" fill="#64748b">{short(d)}</text>')
    for name, (label, color) in NAPR.items():
        pts = [(i, data.get(name, {}).get(d)) for i, d in enumerate(dates)]
        seg, path = [], []
        for i, v in pts:
            if v is None:
                if len(seg) > 1:
                    path.append(seg)
                seg = []
            else:
                seg.append((x(i), y(v['is'])))
        if len(seg) > 1:
            path.append(seg)
        for s in path:
            dd = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in s)
            svg.append(f'<path d="{dd}" fill="none" stroke="{color}" stroke-width="2.2" '
                       f'stroke-linejoin="round" stroke-linecap="round"/>')
        for i, v in pts:
            if v:
                svg.append(f'<circle cx="{x(i):.1f}" cy="{y(v["is"]):.1f}" r="3.2" '
                           f'fill="#fff" stroke="{color}" stroke-width="2"/>')
    svg.append('</svg>')
    return ''.join(svg)


def lost_bars(data, dates):
    """Из-за чего теряем показы: бюджет против ранга, последний день с данными."""
    out = ''
    for name, (label, color) in NAPR.items():
        days = data.get(name, {})
        if not days:
            continue
        d = max(days)
        v = days[d]
        out += f'''<div class="lost" style="--c:{color}">
          <div class="lh"><span class="dot"></span>{label}
            <b>{ru(f"{v['is']:.0f}")}% показов наши</b></div>
          <div class="lbar">
            <i class="mine" style="width:{v['is']:.1f}%"></i>
            <i class="bud"  style="width:{v['budget']:.1f}%"></i>
            <i class="rank" style="width:{v['rank']:.1f}%"></i>
          </div>
          <div class="lleg"><span>Выиграли {ru(f"{v['is']:.0f}")}%</span>
            <span>Не хватило бюджета {ru(f"{v['budget']:.0f}")}%</span>
            <span>Проиграли по ставке и качеству {ru(f"{v['rank']:.0f}")}%</span></div>
        </div>'''
    return out


def table(data, dates):
    rows = ''
    for name, (label, color) in NAPR.items():
        days = data.get(name, {})
        if not days:
            continue
        n = len(days)
        avg_is = sum(v['is'] for v in days.values()) / n
        avg_bud = sum(v['budget'] for v in days.values()) / n
        avg_rank = sum(v['rank'] for v in days.values()) / n
        avg_top = sum(v['top'] for v in days.values()) / n
        rows += f'''<tr><td class="n"><span class="dot sm" style="--c:{color}"></span>{label}</td>
        <td>{ru(f'{avg_is:.0f}')}%</td><td class="{'warn' if avg_bud > 10 else ''}">{ru(f'{avg_bud:.0f}')}%</td>
        <td class="{'warn' if avg_rank > 50 else ''}">{ru(f'{avg_rank:.0f}')}%</td>
        <td>{ru(f'{avg_top:.0f}')}%</td></tr>'''
    return rows


def html(data, dates):
    legend = ''.join(
        f'<span style="--c:{c}"><i></i>{l}</span>' for l, c in NAPR.values())
    period = f'{short(dates[0])} — {short(dates[-1])}' if dates else 'нет данных'
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 11mm 12mm; }}
* {{ box-sizing: border-box; }}
body {{ font: 10pt/1.4 -apple-system,"Helvetica Neue",Arial,sans-serif;
  color:#0f172a; background:#fff; margin:0; }}
.top {{ display:flex; align-items:baseline; justify-content:space-between;
  border-bottom:2.5px solid #0f172a; padding-bottom:7px; margin-bottom:14px; }}
h1 {{ font-size:16pt; margin:0; letter-spacing:-.4px; }}
h1 span {{ color:#2563eb; }}
.date {{ color:#64748b; font-size:9.5pt; }}
h2 {{ font-size:9pt; text-transform:uppercase; letter-spacing:.7px; color:#64748b;
  margin:0 0 8px; font-weight:650; }}
.sub {{ color:#64748b; font-size:8.5pt; margin:-4px 0 9px; }}
.legend {{ display:flex; gap:14px; margin-bottom:6px; font-size:8.5pt; color:#475569; }}
.legend span {{ display:flex; align-items:center; gap:5px; }}
.legend i {{ width:14px; height:2.5px; border-radius:2px; background:var(--c); }}
svg {{ width:100%; height:auto; display:block; margin-bottom:18px; }}
.dot {{ width:7px; height:7px; border-radius:50%; background:var(--c);
  display:inline-block; flex:none; }}
.dot.sm {{ width:6px; height:6px; margin-right:6px; }}
.lost {{ margin-bottom:11px; }}
.lh {{ display:flex; align-items:center; gap:6px; font-size:9.5pt; margin-bottom:4px; }}
.lh b {{ margin-left:auto; color:var(--c); }}
.lbar {{ display:flex; height:11px; border-radius:6px; overflow:hidden;
  border:1px solid #e2e8f0; background:#f8fafc; }}
.lbar i {{ display:block; }}
.lbar .mine {{ background:var(--c); }}
.lbar .bud  {{ background:#fca5a5; }}
.lbar .rank {{ background:#e2e8f0; }}
.lleg {{ display:flex; gap:16px; font-size:8pt; color:#64748b; margin-top:3px; }}
table {{ width:100%; border-collapse:collapse; margin-top:4px; }}
th {{ text-align:right; font-size:7.5pt; color:#64748b; font-weight:550;
  padding:0 7px 5px; border-bottom:1px solid #e2e8f0; text-transform:uppercase;
  letter-spacing:.4px; }}
th:first-child, td.n {{ text-align:left; }}
td {{ text-align:right; padding:5.5px 7px; border-bottom:1px solid #f1f5f9;
  font-variant-numeric:tabular-nums; }}
td.n {{ font-weight:550; }}
.warn {{ color:#b45309; font-weight:650; }}
.note {{ background:#fffbeb; border:1px solid #fde68a; border-radius:8px;
  padding:9px 11px; font-size:8.5pt; color:#78350f; margin-top:14px; }}
.note b {{ display:block; margin-bottom:3px; }}
</style></head><body>
<div class="top"><h1>ДАСТО <span>·</span> Показатели аукциона</h1>
<div class="date">{period}</div></div>

<h2>Доля показов по дням</h2>
<div class="sub">Сколько процентов подходящих поисков мы выиграли</div>
<div class="legend">{legend}</div>
{lines_chart(data, dates)}

<h2>Из-за чего теряем показы</h2>
<div class="sub">Последний день с данными по каждому направлению</div>
{lost_bars(data, dates)}

<h2>В среднем за неделю</h2>
<table><thead><tr><th>Направление</th><th>Доля показов</th>
<th>Потеря: бюджет</th><th>Потеря: ставка и качество</th><th>Показы вверху</th></tr></thead>
<tbody>{table(data, dates)}</tbody></table>

<div class="note"><b>Это не «Статистика аукционов» из интерфейса</b>
Отчёт со сравнением по конкурентам Google через API не отдаёт — его можно открыть
только в кабинете. Здесь данные самого аукциона: какую долю показов мы забрали
и из-за чего потеряли остальные.</div>
</body></html>'''


def main():
    at = token()
    data, dates = pull(at)
    OUT.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    h, pdf = OUT / f'aukcion-{today}.html', OUT / f'aukcion-{today}.pdf'
    h.write_text(html(data, dates), encoding='utf-8')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={pdf}', h.as_uri()], check=True, capture_output=True)
    print(pdf)


if __name__ == '__main__':
    main()
