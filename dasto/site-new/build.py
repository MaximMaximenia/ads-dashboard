# -*- coding: utf-8 -*-
"""Сборка новых страниц dasto.by из блоков реальной страницы-донора.
Вёрстка, шапка, подвал, счётчики и скрипты берутся как есть — ничего не переписывается."""
import re, os, json

BK  = os.path.expanduser('~/Desktop/Реклама/dasto/site-backup-17-12')
OUT = os.path.expanduser('~/Desktop/Реклама/dasto/site-new')
DON = open(os.path.join(BK,'regulirovka-far.html'), encoding='utf-8').read()

def cut(s, a, b):
    i = s.find(a); j = s.find(b, i)
    return s[i:j+len(b)] if i>=0 and j>=0 else ''

PRE       = DON[:DON.find('<meta charset')]
HEADTAIL  = DON[DON.find('<link rel="icon"'):DON.find('</head>')]
HEADTAIL  = re.sub(r'<style>.*?</style>', '', HEADTAIL, flags=re.S)   # адаптив донора убираем
HEADTAIL  = re.sub(r'<script[^>]*application/ld\+json[^>]*>.*?</script>', '', HEADTAIL, flags=re.S)  # разметка донора — вон
BODYSTART = DON[DON.find('<body'):DON.find('<header class="site"')]
HEADER    = cut(DON, '<header class="site"', '</header>')
FOOTER    = cut(DON, '<footer', '</footer>')
REQUEST   = cut(DON, '<section id="zayavka" class="request-sec"', '</section>')
MAPSEC    = cut(DON, '<section id="kontakty" class="map-sec"', '</section>')
FAQSEC    = cut(DON, '<section class="faq-sec" id="faq"', '</section>')
TAILSCR   = DON[DON.rfind('</footer>')+len('</footer>'):]

def depth(d):
    """../ нужной глубины: 1 — /stranica/, 2 — /blog/statya/"""
    return '../'*d

def fix(block, d):
    """переписывает относительные пути под нужную глубину"""
    if d == 1: return block
    return re.sub(r'(src|href|srcset|action|content)="\.\./', lambda m: '%s="%s'%(m.group(1), depth(d)), block)

CHECK = ('<svg viewBox="0 0 24 24" fill="none" aria-hidden="true">'
         '<rect x="2.5" y="2.5" width="19" height="19" rx="5" stroke="#E88538" stroke-width="2"/>'
         '<path d="M7.5 12.3l3 3 6-6.3" stroke="#E88538" stroke-width="2.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

def page(*, slug, d, title, desc, h1, h1hl, crumb, hero, heroalt, points,
         body, ld=(), faq=None, with_map=False, req=None, bodyclass='page-service'):
    """собирает одну страницу"""
    P = depth(d)
    og_img = 'https://dasto.by/img/og-dasto.jpg'
    url = 'https://dasto.by/%s/'%slug
    head = [
      '<meta charset="UTF-8">',
      '<meta name="viewport" content="width=device-width, initial-scale=1">',
      '<title>%s</title>'%title,
      '<meta name="description" content="%s">'%desc,
      '<link rel="canonical" href="%s">'%url,
      '<meta property="og:type" content="website">',
      '<meta property="og:title" content="%s">'%title.split(' | ')[0],
      '<meta property="og:description" content="%s">'%desc,
      '<meta property="og:url" content="%s">'%url,
      '<meta property="og:image" content="%s">'%og_img,
    ]
    for obj in ld:
        head.append('<script type="application/ld+json">%s</script>'%json.dumps(obj, ensure_ascii=False))
    pts = ''.join('<li>%s<span>%s</span></li>'%(CHECK,p) for p in points)
    hero_html = (
      '<section class="sv-hero">\n'
      '  <img class="sv-hero-bg" src="%simg/%s" alt="%s" width="2000" height="1333" fetchpriority="high">\n'
      '  <div class="wrap sv-hero-in">\n'
      '    <nav class="crumbs" aria-label="Хлебные крошки"><a href="%s">Главная</a><span>›</span><span>%s</span></nav>\n'
      '    <h1>%s <span class="hl">%s</span></h1>\n'
      '    <ul class="hero-points sv-points">%s</ul>\n'
      '  </div>\n'
      '</section>'%(P, hero, heroalt, P, crumb, h1, h1hl, pts)
    )
    parts = [hero_html]
    if with_map:  parts.append(fix(MAPSEC, d))
    parts.append(body)
    if req: parts.append(req)
    if faq: parts.append(faq)
    html = ('<!DOCTYPE html>\n<html lang="ru">\n<head>\n' + PRE[PRE.find('<!-- Google Tag Manager'):]
            + '\n'.join(head) + '\n' + fix(HEADTAIL, d) + '</head>\n'
            + BODYSTART.replace('<body class="page-service">','<body class="%s">'%bodyclass).replace('"../','"%s'%P)
            + fix(HEADER, d) + '\n<main>\n' + '\n'.join(parts) + '\n</main>\n'
            + fix(FOOTER, d) + fix(TAILSCR, d))
    path = os.path.join(OUT, slug, 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path,'w',encoding='utf-8').write(html)
    return path, len(html)

if __name__ == '__main__':
    print('блоки:', {k:len(v) for k,v in
      dict(PRE=PRE,HEADTAIL=HEADTAIL,BODYSTART=BODYSTART,HEADER=HEADER,FOOTER=FOOTER,
           REQUEST=REQUEST,MAPSEC=MAPSEC,FAQSEC=FAQSEC,TAILSCR=TAILSCR).items()})

def request_block(d=1, img='zayavka.webp', alt='Автосервис Дасто в Минске',
                  h2='Запишитесь в&nbsp;сервис', lead='Приедете к назначенному времени — без очереди. Перезвоним в течение 15 минут.',
                  service='Заявка со страницы', btn='Записаться'):
    """блок заявки донора с подставленным текстом; форма и поля не меняются"""
    s = REQUEST
    s = re.sub(r'<img class="request-bg"[^>]*>',
        '<img class="request-bg" src="%simg/%s" alt="%s" width="1500" height="999" loading="lazy">'%(depth(d),img,alt), s)
    s = re.sub(r'<h2>.*?</h2>', '<h2>%s</h2>'%h2, s, flags=re.S)
    s = re.sub(r'<p class="form-lead">.*?</p>', '<p class="form-lead">%s</p>'%lead, s, flags=re.S)
    s = re.sub(r'(name="service" value=")[^"]*"', r'\g<1>%s"'%service, s)
    s = re.sub(r'(<button class="btn btn-accent" type="submit">).*?(</button>)', r'\g<1>%s\g<2>'%btn, s, flags=re.S)
    return fix(s, d)
