import re,sys,os,glob
OUT=os.path.expanduser('~/Desktop/Реклама/dasto/site-new')
os.makedirs(os.path.join(OUT,'_preview'),exist_ok=True)
for src in sys.argv[1:]:
    p=os.path.join(OUT,src,'index.html')
    if not os.path.exists(p): print('нет файла:',p); continue
    s=open(p,encoding='utf-8').read()
    s=re.sub(r'(src|href|srcset|action)="(\.\./)+', lambda m:'%s="https://dasto.by/'%m.group(1), s)
    name=src.replace('/','-')+'.html'
    open(os.path.join(OUT,'_preview',name),'w',encoding='utf-8').write(s)
    print('превью:',name)
