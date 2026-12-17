# -*- coding: utf-8 -*-
"""Разбор страницы-донора на части. Вёрстка берётся как есть."""
import re, json, io, os

BK = os.path.expanduser('~/Desktop/Реклама/dasto/site-backup-17-12')
DON = open(os.path.join(BK,'regulirovka-far.html'), encoding='utf-8').read()

def head_parts(s):
    """всё от начала до <title> и от </head> — чтобы вставить свою мету"""
    i = s.find('<meta charset')
    pre = s[:i]                      # GTM + gtag — трогать нельзя
    j = s.find('<link rel="icon"')
    k = s.find('</head>')
    tail = s[j:k]                    # фавиконки, шрифты, css
    return pre, tail

def between(s, start_pat, end_pat):
    a = s.find(start_pat); b = s.find(end_pat, a)
    return s[a:b+len(end_pat)] if a>=0 and b>=0 else ''

PRE, HEADTAIL = head_parts(DON)
HEADER = between(DON, '<header class="site"', '</header>')
FOOTER = between(DON, '<footer', '</footer>')
REQUEST = between(DON, '<section id="zayavka" class="request-sec"', '</section>')
FAQSEC  = between(DON, '<section class="faq-sec"', '</section>')
# всё после </footer> — скрипты, модалки
TAILSCR = DON[DON.rfind('</footer>')+len('</footer>'):]
# инлайн-стиль из head (адаптив hero)
INLINE = between(DON, '<style>', '</style>')

for n,v in [('PRE',PRE),('HEADTAIL',HEADTAIL),('HEADER',HEADER),('FOOTER',FOOTER),
            ('REQUEST',REQUEST),('FAQSEC',FAQSEC),('TAILSCR',TAILSCR),('INLINE',INLINE)]:
    print('%-9s %6d символов  %s'%(n,len(v),'OK' if v else '— ПУСТО —'))

MAPSEC = between(DON, '<section id="kontakty" class="map-sec"', '</section>')
RVSEC  = between(DON, '<section id="otzyvy" class="rv-sec"', '</section>')
print('MAPSEC   %6d  RVSEC %6d'%(len(MAPSEC),len(RVSEC)))
# проверка целостности: сколько открывающих section внутри вырезанных кусков
for n,v in [('REQUEST',REQUEST),('MAPSEC',MAPSEC),('RVSEC',RVSEC),('FAQSEC',FAQSEC)]:
    import re as _re
    o=len(_re.findall(r'<section\b',v)); c=len(_re.findall(r'</section>',v))
    print('  %-8s открыто %d, закрыто %d  %s'%(n,o,c,'целый' if o==c else 'ОБРЕЗАН'))
