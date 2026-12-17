# -*- coding: utf-8 -*-
"""Добавляет в подвал три ссылки на новые разделы. Больше ничего не трогает."""
import os, re, shutil

BK=os.path.expanduser('~/Desktop/Реклама/dasto/site-backup-17-12')
OUT=os.path.expanduser('~/Desktop/Реклама/dasto/site-new/patched')
FILES=['index.html','razval-shozhdenie.html','regulirovka-far.html','remont-tormozov.html',
       'protochka-diskov.html','remont-podveski.html','remont-dvigatelya.html',
       'remont-glushiteley.html','zamena-kolodok.html','zamena-masla.html',
       'kompyuternaya-diagnostika.html','zamena-grm.html']

ANCHOR='<li><a href="%sremont-glushiteley/">Ремонт и замена глушителя</a></li>'
NEW=('<li><a href="%smarki/">Ремонт по маркам</a></li>'
     '<li><a href="%so-kompanii/">О компании</a></li>'
     '<li><a href="%sblog/">Блог</a></li>')

ok=[]; bad=[]
for f in FILES:
    src=os.path.join(BK,f)
    s=open(src,encoding='utf-8').read()
    pref='' if f=='index.html' else '../'
    a=ANCHOR%pref
    cnt=s.count(a)
    if cnt!=1:
        bad.append((f,'якорь найден %d раз'%cnt)); continue
    add=NEW%(pref,pref,pref)
    s2=s.replace(a, a+add, 1)
    # контроль: длина выросла ровно на длину вставки, остальное не тронуто
    if len(s2)-len(s)!=len(add):
        bad.append((f,'неожиданное изменение длины')); continue
    # куда положить: главная в корень, остальные в папку услуги
    dst = os.path.join(OUT,'index.html') if f=='index.html' else os.path.join(OUT,f[:-5],'index.html')
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    open(dst,'w',encoding='utf-8').write(s2)
    ok.append(f)

print('пропатчено: %d'%len(ok))
for f in ok: print('   ',f)
if bad:
    print('НЕ ТРОНУТЫ:')
    for f,why in bad: print('   %s — %s'%(f,why))
