#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ДАСТО — автоматика: включение по будням и выключение по лимиту 30 $.
   on    — включить рабочие кампании (только пн-пт)
   check — посчитать расход за сегодня, при >= ЛИМИТ выключить всё
   off   — выключить всё
"""
import sys, json, urllib.request, datetime, os, pathlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report as R

LIMIT = 30.0
RABOCHIE = ['СТО - Общая', 'СТО - По маркам', 'Развал-схождение', 'Регулировка фар']
LOG = pathlib.Path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'avto.log'))


def zapis(s):
    t = datetime.datetime.now().strftime('%d.%m %H:%M')
    LOG.open('a').write(f'{t}  {s}\n')
    print(s)


def mutate(at, ops):
    req = urllib.request.Request(
        f'https://googleads.googleapis.com/v26/customers/{R.CUST}/campaigns:mutate',
        data=json.dumps({'operations': ops}).encode(),
        headers={'Authorization': f'Bearer {at}', 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req))['results']


def spisok(at, status, imena=None):
    q = f"SELECT campaign.resource_name, campaign.name FROM campaign WHERE campaign.status = '{status}'"
    if imena:
        q += ' AND campaign.name IN (' + ','.join(f"'{i}'" for i in imena) + ')'
    return [(r['campaign']['resourceName'], r['campaign']['name']) for r in R.gaql(at, q)]


def smena(at, pary, novyj):
    if not pary:
        return []
    mutate(at, [{'update': {'resourceName': rn, 'status': novyj}, 'updateMask': 'status'}
                for rn, _ in pary])
    return [n for _, n in pary]


def rashod(at):
    rows = R.gaql(at, 'SELECT metrics.cost_micros FROM campaign WHERE segments.date DURING TODAY')
    return sum(int(r.get('metrics', {}).get('costMicros', 0)) for r in rows) / 1e6


def main():
    rezhim = sys.argv[1] if len(sys.argv) > 1 else 'check'
    at = R.token()

    if rezhim == 'on':
        if datetime.date.today().weekday() >= 5:
            zapis('on: выходной, не включаю')
            return
        if rashod(at) >= LIMIT:
            zapis(f'on: сегодня уже потрачено {rashod(at):.2f} $, не включаю')
            return
        vkl = smena(at, spisok(at, 'PAUSED', RABOCHIE), 'ENABLED')
        zapis(f'on: включено {len(vkl)} — {", ".join(vkl) if vkl else "нечего"}')

    elif rezhim == 'off':
        vykl = smena(at, spisok(at, 'ENABLED'), 'PAUSED')
        zapis(f'off: выключено {len(vykl)} — {", ".join(vykl) if vykl else "нечего"}')

    else:
        s = rashod(at)
        if s < LIMIT:
            zapis(f'check: {s:.2f} $ — работаем')
            return
        vykl = smena(at, spisok(at, 'ENABLED'), 'PAUSED')
        ostalos = spisok(at, 'ENABLED')
        zapis(f'check: ЛИМИТ {s:.2f} $ — выключено {len(vykl)}, осталось ENABLED {len(ostalos)}')
        if not vykl and not ostalos:
            return
        try:
            import subprocess
            subprocess.run([os.path.expanduser('~/.claude/bin/tg.sh'),
                            f'ДАСТО: лимит {s:.2f} $ — кампании выключены ({len(vykl)} шт.)'],
                           check=False)
        except Exception:
            pass


main()
