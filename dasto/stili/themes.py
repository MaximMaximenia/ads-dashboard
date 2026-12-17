# -*- coding: utf-8 -*-
"""20 стилей из каталога ui-ux-pro-max, все в светлой теме."""

F = {
 'inter': 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap',
 'space': 'https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&display=swap',
 'jakarta': 'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap',
 'archivo': 'https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;700;900&family=Source+Serif+4:ital,wght@0,400;1,400&display=swap',
 'plex': 'https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap',
 'mono': 'https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&display=swap',
 'dmsans': 'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700;900&display=swap',
 'outfit': 'https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800;900&display=swap',
 'nunito': 'https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;900&display=swap',
 'lora': 'https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;1,400&family=Archivo:wght@400;600;700&display=swap',
 'syne': 'https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&display=swap',
 'bebas': 'https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;700&display=swap',
 'rubik': 'https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;900&display=swap',
 'manrope': 'https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700;800&display=swap',
}

# общие куски
def cards_colors(cols, mode='solid'):
    out = ''
    for i, c in enumerate(cols, 1):
        out += f'.c{i}{{--c:{c}}} .r{i}{{--c:{c}}} .t{i}{{--c:{c}}}\n'
    return out

BLUE4 = ['#2563eb', '#ea580c', '#0891b2', '#7c3aed']

THEMES = []


def add(slug, name, note, font, margin, css):
    THEMES.append(dict(slug=slug, name=name, note=note, font=font,
                       margin=margin, css=css))


# ── 1. Neubrutalism ───────────────────────────────────────────────────────────
add('01-neubrutalism', 'Neubrutalism', 'чёрные рамки, жёсткие тени, чистый цвет',
    F['space'], '10mm', '''
body{background:#fffdf5;color:#000;font-family:"Space Grotesk",sans-serif;font-weight:500}
header{background:#ffdb58;border:2.5px solid #000;box-shadow:4px 4px 0 #000;
 padding:11px 14px;margin-bottom:15px}
h1{font-size:20pt;font-weight:700;text-transform:uppercase;letter-spacing:-1px}
.s{font-size:7.5pt;font-weight:700;text-transform:uppercase;letter-spacing:1.4px}
.hr{font-size:7.5pt;font-weight:700;text-transform:uppercase}
.hr b{font-size:11pt}
h2{display:inline-block;background:#000;color:#fffdf5;font-size:8.5pt;font-weight:700;
 text-transform:uppercase;letter-spacing:2px;padding:3px 9px;margin:0 0 9px}
.kpi .t{border:2.5px solid #000;box-shadow:4px 4px 0 #000;background:#fff;padding:8px 10px}
.kpi .t2{background:#4ecdc4}.kpi .t3{background:#ffdb58}.kpi .t5{background:#c4a7f5}
.kpi .l{font-size:6.5pt;font-weight:700;text-transform:uppercase;letter-spacing:1.2px}
.kpi .v{font-size:16pt;font-weight:700;letter-spacing:-1px;margin-top:2px}
.c{border:2.5px solid #000;box-shadow:4px 4px 0 #000;padding:9px 11px;background:var(--c)}
''' + cards_colors(['#4d7cfe', '#ff6b6b', '#4ecdc4', '#c4a7f5']) + '''
.n{font-size:9.5pt;font-weight:700;text-transform:uppercase;min-height:26px;line-height:1.1}
.big{font-size:20pt;font-weight:700;letter-spacing:-1.3px;margin-top:4px}
.cap{font-size:6.5pt;font-weight:700;text-transform:uppercase;letter-spacing:1.2px}
.tr{height:8px;border:2.5px solid #000;background:#fff;margin:8px 0 7px}
.tr i{background:#000}
.kv{font-size:8pt;font-weight:600;border-top:1.5px solid #000}
table{border:2.5px solid #000;box-shadow:4px 4px 0 #000;background:#fff}
th{font-size:6.5pt;font-weight:700;text-transform:uppercase;letter-spacing:1.2px;
 padding:7px 9px;border-bottom:2.5px solid #000}
td{padding:6px 9px;border-bottom:1.5px solid #000;font-weight:600;font-size:8.5pt}
tfoot td{background:#ffdb58;font-weight:700;border-top:2.5px solid #000;border-bottom:none}
.sq{width:9px;height:9px;border:2px solid #000;background:var(--c);margin-right:7px}
.foot{font-size:7pt;font-weight:700;text-transform:uppercase;letter-spacing:1px;
 border-top:2.5px solid #000;padding-top:6px}
''')

# ── 2. Bento Box Grid ─────────────────────────────────────────────────────────
add('02-bento', 'Bento Box Grid', 'плитки, крупные радиусы, мягкая тень',
    F['jakarta'], '9mm', '''
body{background:#f3f4f7;color:#111827;font-family:"Plus Jakarta Sans",sans-serif}
header{background:#fff;border-radius:20px;padding:14px 16px;margin-bottom:10px;
 box-shadow:0 1px 3px rgba(17,24,39,.07)}
h1{font-size:17pt;font-weight:800;letter-spacing:-.7px}
.s{font-size:8pt;color:#6b7280;margin-top:2px}
.hr{font-size:8pt;color:#6b7280}.hr b{font-size:11pt;color:#111827}
h2{font-size:8pt;text-transform:uppercase;letter-spacing:1px;color:#6b7280;
 font-weight:700;margin:0 0 9px;padding-left:4px}
.kpi{gap:10px}
.kpi .t{background:#fff;border-radius:18px;padding:13px 15px;
 box-shadow:0 1px 3px rgba(17,24,39,.07)}
.kpi .hi{background:linear-gradient(140deg,#4f46e5,#7c3aed);color:#fff}
.kpi .t3.hi{background:linear-gradient(140deg,#0ea5e9,#2563eb)}
.kpi .l{font-size:7pt;text-transform:uppercase;letter-spacing:.9px;color:#6b7280}
.kpi .hi .l{color:rgba(255,255,255,.8)}
.kpi .v{font-size:18pt;font-weight:800;letter-spacing:-1px;margin-top:3px}
.cards{gap:10px}
.c{background:#fff;border-radius:18px;padding:13px 15px;
 box-shadow:0 1px 3px rgba(17,24,39,.07)}
''' + cards_colors(BLUE4) + '''
.n{font-weight:700;font-size:10pt;min-height:26px;letter-spacing:-.2px}
.big{font-size:20pt;font-weight:800;color:var(--c);letter-spacing:-1.2px}
.cap{font-size:7pt;color:#6b7280}
.tr{height:6px;border-radius:99px;background:#f3f4f6;margin:9px 0 7px}
.tr i{background:var(--c);border-radius:99px}
.kv{font-size:8.5pt}.kv span{color:#6b7280}
table{background:#fff;border-radius:18px;overflow:hidden;
 box-shadow:0 1px 3px rgba(17,24,39,.07)}
th{font-size:7pt;text-transform:uppercase;letter-spacing:.8px;color:#6b7280;
 font-weight:700;padding:11px 14px 8px}
td{padding:7px 14px;border-top:1px solid #f3f4f6;font-size:9pt}
td:first-child{font-weight:600}
tfoot td{font-weight:800;border-top:2px solid #111827}
.sq{width:8px;height:8px;border-radius:99px;background:var(--c);margin-right:8px}
.foot{font-size:7.5pt;color:#9ca3af;padding-left:4px}
''')

# ── 3. Swiss Modernism 2.0 ────────────────────────────────────────────────────
add('03-swiss', 'Swiss Modernism 2.0', 'сетка, чёрное на белом, один акцент',
    F['inter'], '13mm', '''
body{background:#fff;color:#000;font-family:Inter,Helvetica,sans-serif}
header{border-bottom:3px solid #000;padding-bottom:10px;margin-bottom:20px;
 align-items:flex-end}
h1{font-size:27pt;font-weight:700;letter-spacing:-1.3px;text-transform:uppercase;
 line-height:.95}
.s{font-size:7.5pt;text-transform:uppercase;letter-spacing:1.6px;color:#8a8a8a;
 margin-top:5px}
.hr{font-size:7.5pt;text-transform:uppercase;letter-spacing:1px;color:#8a8a8a}
.hr b{font-size:11pt;color:#000;letter-spacing:0}
h2{font-size:7.5pt;text-transform:uppercase;letter-spacing:1.8px;font-weight:700;
 border-bottom:1px solid #000;padding-bottom:4px;margin:0 0 10px}
.kpi .t{border-top:1px solid #000;padding-top:6px}
.kpi .l{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.1px;color:#8a8a8a}
.kpi .v{font-size:18pt;font-weight:700;letter-spacing:-1px;margin-top:2px}
.kpi .hi .v{color:#ff3b00}
.c{}
.n{font-size:10.5pt;font-weight:700;min-height:28px;letter-spacing:-.3px}
.big{font-size:24pt;font-weight:700;letter-spacing:-1.5px;line-height:1}
.cap{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.1px;color:#8a8a8a;
 margin-top:2px}
.tr{height:5px;background:#f0f0f0;margin:10px 0 7px}.tr i{background:#000}
.kv{font-size:8.5pt;border-top:1px solid #f0f0f0}.kv span{color:#8a8a8a}
th{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.1px;font-weight:700;
 padding:0 7px 6px;border-bottom:1px solid #000}
td{padding:6px 7px;border-bottom:1px solid #f0f0f0;font-size:9pt}
tfoot td{border-top:2px solid #000;border-bottom:none;font-weight:700}
.sq{display:none}
.foot{font-size:6.5pt;text-transform:uppercase;letter-spacing:1px;color:#8a8a8a;
 border-top:1px solid #000;padding-top:6px}
''')

# ── 4. Executive Dashboard ────────────────────────────────────────────────────
add('04-executive', 'Executive Dashboard', 'тёмная шапка, карточки со статус-полосой',
    F['plex'], '9mm', '''
body{background:#eef2f7;color:#0f172a;font-family:"IBM Plex Sans",sans-serif}
header{background:#132337;color:#fff;border-radius:10px;padding:12px 15px;
 margin-bottom:14px}
h1{font-size:14pt;font-weight:600;letter-spacing:-.3px}
.s{font-size:8pt;opacity:.65;margin-top:2px}
.hr{font-size:8pt;opacity:.75}.hr b{font-size:11pt;opacity:1}
h2{font-size:7.5pt;text-transform:uppercase;letter-spacing:1px;color:#64748b;
 font-weight:600;margin:0 0 8px}
.kpi .t{background:#fff;border:1px solid #dbe3ec;border-left:4px solid #cbd5e1;
 border-radius:8px;padding:9px 11px;box-shadow:0 1px 2px rgba(15,23,42,.05)}
.kpi .hi{border-left-color:#1d6ff2}.kpi .hi .v{color:#1d6ff2}
.kpi .l{font-size:7pt;color:#64748b;text-transform:uppercase;letter-spacing:.6px}
.kpi .v{font-size:16pt;font-weight:600;letter-spacing:-.8px;margin-top:2px}
.c{background:#fff;border:1px solid #dbe3ec;border-left:4px solid var(--c);
 border-radius:8px;padding:9px 11px;box-shadow:0 1px 2px rgba(15,23,42,.05)}
''' + cards_colors(BLUE4) + '''
.n{font-weight:600;font-size:9.5pt;min-height:26px}
.big{font-size:16pt;font-weight:600;color:var(--c);letter-spacing:-.7px}
.cap{font-size:7pt;color:#64748b;text-transform:uppercase;letter-spacing:.6px}
.tr{height:5px;border-radius:3px;background:#f1f5f9;margin:8px 0 7px}
.tr i{background:var(--c)}
.kv{font-size:8.5pt}.kv span{color:#64748b}
table{background:#fff;border:1px solid #dbe3ec;border-radius:8px;overflow:hidden}
th{font-size:7pt;text-transform:uppercase;letter-spacing:.6px;color:#64748b;
 font-weight:600;padding:9px 11px 7px;border-bottom:1px solid #dbe3ec}
td{padding:6px 11px;border-bottom:1px solid #f1f5f9;font-size:9pt}
tbody tr:nth-child(odd){background:#fafcfe}
tfoot td{font-weight:700;border-top:2px solid #0f172a;border-bottom:none}
.sq{width:7px;height:7px;border-radius:99px;background:var(--c);margin-right:8px}
.foot{font-size:7.5pt;color:#94a3b8}
''')

# ── 5. Editorial Grid / Magazine ──────────────────────────────────────────────
add('05-editorial', 'Editorial Grid / Magazine', 'журнальная вёрстка, сериф, выноски',
    F['lora'], '14mm', '''
body{background:#fbf9f4;color:#141414;font-family:Lora,Georgia,serif}
header{border-bottom:1px solid #141414;padding-bottom:9px;margin-bottom:18px;
 align-items:flex-end}
h1{font:700 30pt/.95 Archivo,sans-serif;letter-spacing:-1.4px}
.s{font:400 7.5pt/1 Archivo,sans-serif;letter-spacing:2.6px;text-transform:uppercase;
 color:#9a2d1f;margin-top:6px}
.hr{font:400 7.5pt/1.6 Archivo,sans-serif;letter-spacing:1.2px;text-transform:uppercase;
 color:#7a7569}
.hr b{font-size:10.5pt;color:#141414;letter-spacing:0}
h2{font:700 7.5pt/1 Archivo,sans-serif;letter-spacing:2.4px;text-transform:uppercase;
 color:#9a2d1f;margin:0 0 10px}
.kpi{border-top:2px solid #141414;border-bottom:1px solid #141414;gap:0}
.kpi .t{padding:9px 12px;border-left:1px solid #d9d4c7}
.kpi .t1{border-left:none;padding-left:0}
.kpi .l{font:400 6.5pt/1 Archivo,sans-serif;letter-spacing:1.4px;
 text-transform:uppercase;color:#7a7569;margin-top:4px}
.kpi .v{font:700 19pt/1 Archivo,sans-serif;letter-spacing:-1px}
.kpi .hi .v{color:#9a2d1f}
.cards{gap:16px}
.n{font:700 10.5pt/1.15 Archivo,sans-serif;border-bottom:1px solid #141414;
 padding-bottom:5px;min-height:30px}
.big{font:700 22pt/1 Archivo,sans-serif;color:#9a2d1f;letter-spacing:-1.3px;
 margin-top:8px}
.cap{font:400 6.5pt/1 Archivo,sans-serif;letter-spacing:1.2px;text-transform:uppercase;
 color:#7a7569;margin-top:3px}
.tr{height:4px;background:#e8e3d6;margin:9px 0 6px}.tr i{background:#9a2d1f}
.kv{font-size:9pt;border-top:1px dotted #d9d4c7}.kv span{color:#7a7569}
th{font:400 6.5pt/1 Archivo,sans-serif;letter-spacing:1.3px;text-transform:uppercase;
 color:#7a7569;padding:0 8px 6px;border-bottom:2px solid #141414}
td{padding:6px 8px;border-bottom:1px solid #d9d4c7;font-size:9.5pt}
td:first-child{font:600 9pt Archivo,sans-serif}
tfoot td{border-top:2px solid #141414;border-bottom:none;font-weight:700}
.sq{display:none}
.foot{font:400 6.5pt/1.4 Archivo,sans-serif;letter-spacing:.9px;text-transform:uppercase;
 color:#7a7569;border-top:1px solid #141414;padding-top:7px}
''')

# ── 6. Bauhaus ────────────────────────────────────────────────────────────────
add('06-bauhaus', 'Bauhaus', 'первичные цвета, круги и квадраты, геометрия',
    F['archivo'], '12mm', '''
body{background:#f4f1ea;color:#1a1a1a;font-family:Archivo,sans-serif}
header{border-bottom:5px solid #1a1a1a;padding-bottom:10px;margin-bottom:18px}
h1{font-size:24pt;font-weight:900;text-transform:uppercase;letter-spacing:-1px}
.s{font-size:7.5pt;font-weight:600;text-transform:uppercase;letter-spacing:2px;
 margin-top:4px}
.hr{font-size:7.5pt;text-transform:uppercase;letter-spacing:1.2px}
.hr b{font-size:11pt}
h2{font-size:8pt;font-weight:700;text-transform:uppercase;letter-spacing:2px;
 margin:0 0 10px;padding-left:16px;position:relative}
h2::before{content:"";position:absolute;left:0;top:1px;width:10px;height:10px;
 border-radius:99px;background:#d7262a}
.kpi .t{padding:10px 12px;background:#fff;border:2px solid #1a1a1a}
.kpi .t2{background:#d7262a;color:#fff}.kpi .t3{background:#f2c200}
.kpi .t5{background:#1a4fa3;color:#fff}
.kpi .l{font-size:6.5pt;font-weight:600;text-transform:uppercase;letter-spacing:1.3px}
.kpi .v{font-size:17pt;font-weight:900;letter-spacing:-1px;margin-top:2px}
.c{background:#fff;border:2px solid #1a1a1a;padding:10px 12px;position:relative}
.c::before{content:"";position:absolute;right:10px;top:10px;width:14px;height:14px;
 background:var(--c);border-radius:99px}
''' + cards_colors(['#1a4fa3', '#d7262a', '#f2c200', '#1a1a1a']) + '''
.n{font-size:10pt;font-weight:700;text-transform:uppercase;min-height:28px;
 padding-right:22px;line-height:1.1}
.big{font-size:21pt;font-weight:900;letter-spacing:-1.3px}
.cap{font-size:6.5pt;font-weight:600;text-transform:uppercase;letter-spacing:1.3px}
.tr{height:8px;background:#e5e0d5;margin:8px 0 7px}.tr i{background:var(--c)}
.kv{font-size:8.5pt;border-top:1px solid #e5e0d5}
th{font-size:6.5pt;font-weight:700;text-transform:uppercase;letter-spacing:1.3px;
 padding:0 8px 7px;border-bottom:3px solid #1a1a1a}
td{padding:6px 8px;border-bottom:1px solid #d8d2c4;font-size:9pt}
tfoot td{background:#f2c200;font-weight:900;border-top:3px solid #1a1a1a;border-bottom:none}
.sq{width:10px;height:10px;background:var(--c);margin-right:8px}
.foot{font-size:6.5pt;font-weight:600;text-transform:uppercase;letter-spacing:1.2px;
 border-top:3px solid #1a1a1a;padding-top:7px}
''')

# ── 7. Memphis Design ─────────────────────────────────────────────────────────
add('07-memphis', 'Memphis Design', 'восьмидесятые, пастель и кислота, скосы',
    F['rubik'], '11mm', '''
body{background:#fdf6ec;color:#17181c;font-family:Rubik,sans-serif}
header{background:#ff4f87;color:#fff;border:3px solid #17181c;padding:11px 14px;
 margin-bottom:16px;box-shadow:6px 6px 0 #00c2a8}
h1{font-size:19pt;font-weight:900;text-transform:uppercase;letter-spacing:-.6px}
.s{font-size:7.5pt;font-weight:500;text-transform:uppercase;letter-spacing:1.6px;
 opacity:.9}
.hr{font-size:7.5pt;text-transform:uppercase}.hr b{font-size:11pt}
h2{font-size:8pt;font-weight:700;text-transform:uppercase;letter-spacing:1.8px;
 margin:0 0 9px;background:#ffd93d;border:2px solid #17181c;display:inline-block;
 padding:3px 9px}
.kpi .t{border:2.5px solid #17181c;padding:8px 10px;background:#fff}
.kpi .t1{box-shadow:3px 3px 0 #ffd93d}.kpi .t2{box-shadow:3px 3px 0 #ff4f87}
.kpi .t3{box-shadow:3px 3px 0 #00c2a8}.kpi .t4{box-shadow:3px 3px 0 #8b5cf6}
.kpi .t5{box-shadow:3px 3px 0 #ff9f1c}.kpi .t6{box-shadow:3px 3px 0 #2ec4f1}
.kpi .l{font-size:6.5pt;font-weight:500;text-transform:uppercase;letter-spacing:1.2px}
.kpi .v{font-size:16pt;font-weight:900;letter-spacing:-.8px;margin-top:2px}
.c{border:2.5px solid #17181c;padding:9px 11px;background:#fff;
 box-shadow:4px 4px 0 var(--c)}
''' + cards_colors(['#2ec4f1', '#ff4f87', '#00c2a8', '#8b5cf6']) + '''
.n{font-size:9.5pt;font-weight:700;text-transform:uppercase;min-height:26px;
 line-height:1.1}
.big{font-size:19pt;font-weight:900;color:var(--c);letter-spacing:-1.1px;margin-top:3px}
.cap{font-size:6.5pt;font-weight:500;text-transform:uppercase;letter-spacing:1.2px}
.tr{height:8px;border:2px solid #17181c;background:#fff;margin:8px 0 7px}
.tr i{background:var(--c)}
.kv{font-size:8.5pt;border-top:1.5px dashed #17181c}
table{border:2.5px solid #17181c;background:#fff;box-shadow:5px 5px 0 #ffd93d}
th{font-size:6.5pt;font-weight:700;text-transform:uppercase;letter-spacing:1.2px;
 padding:8px 10px;border-bottom:2.5px solid #17181c}
td{padding:6px 10px;border-bottom:1.5px dashed #17181c;font-size:9pt}
tfoot td{background:#00c2a8;color:#fff;font-weight:900;border-top:2.5px solid #17181c;
 border-bottom:none}
.sq{width:9px;height:9px;border-radius:99px;background:var(--c);
 border:2px solid #17181c;margin-right:7px}
.foot{font-size:7pt;font-weight:500;text-transform:uppercase;letter-spacing:1.2px;
 border-top:2.5px solid #17181c;padding-top:7px}
''')

# ── 8. Vibrant & Block-based ──────────────────────────────────────────────────
add('08-vibrant', 'Vibrant & Block-based', 'крупные цветные блоки без рамок',
    F['dmsans'], '9mm', '''
body{background:#fff;color:#101014;font-family:"DM Sans",sans-serif}
header{background:#101014;color:#fff;border-radius:14px;padding:14px 16px;
 margin-bottom:10px}
h1{font-size:18pt;font-weight:900;letter-spacing:-.8px}
.s{font-size:8pt;opacity:.6;margin-top:2px}
.hr{font-size:8pt;opacity:.7}.hr b{font-size:11pt;opacity:1}
h2{font-size:7.5pt;text-transform:uppercase;letter-spacing:1.4px;font-weight:700;
 color:#71717a;margin:0 0 9px}
.kpi{gap:9px}
.kpi .t{border-radius:14px;padding:12px 14px;background:#f4f4f5}
.kpi .t2{background:#111827;color:#fff}.kpi .t3{background:#4338ca;color:#fff}
.kpi .l{font-size:7pt;text-transform:uppercase;letter-spacing:.9px;opacity:.6}
.kpi .v{font-size:18pt;font-weight:900;letter-spacing:-1.1px;margin-top:3px}
.cards{gap:9px}
.c{border-radius:14px;padding:13px 15px;background:var(--c);color:#fff}
''' + cards_colors(['#2563eb', '#f97316', '#0d9488', '#7c3aed']) + '''
.n{font-size:10pt;font-weight:700;min-height:26px;letter-spacing:-.2px;opacity:.95}
.big{font-size:21pt;font-weight:900;letter-spacing:-1.3px}
.cap{font-size:7pt;opacity:.7;text-transform:uppercase;letter-spacing:.9px}
.tr{height:6px;border-radius:99px;background:rgba(255,255,255,.3);margin:9px 0 7px}
.tr i{background:#fff;border-radius:99px}
.kv{font-size:8.5pt}.kv span{opacity:.75}
table{background:#f4f4f5;border-radius:14px;overflow:hidden}
th{font-size:7pt;text-transform:uppercase;letter-spacing:.9px;color:#71717a;
 font-weight:700;padding:11px 14px 8px}
td{padding:7px 14px;border-top:1px solid #e4e4e7;font-size:9pt}
td:first-child{font-weight:700}
tfoot td{background:#101014;color:#fff;font-weight:900;border:none}
.sq{width:9px;height:9px;border-radius:4px;background:var(--c);margin-right:8px}
.foot{font-size:7.5pt;color:#a1a1aa}
''')

# ── 9. Bold Typography ────────────────────────────────────────────────────────
add('09-bold-type', 'Bold Typography', 'постер: цифры огромные, всё остальное мелко',
    F['bebas'], '12mm', '''
body{background:#fff;color:#0a0a0a;font-family:Inter,sans-serif}
header{border-bottom:2px solid #0a0a0a;padding-bottom:8px;margin-bottom:20px;
 align-items:flex-end}
h1{font:400 38pt/.85 "Bebas Neue",sans-serif;letter-spacing:1px}
.s{font-size:7pt;text-transform:uppercase;letter-spacing:2.4px;color:#8c8c8c;
 margin-top:6px}
.hr{font-size:7pt;text-transform:uppercase;letter-spacing:1.6px;color:#8c8c8c}
.hr b{font:400 15pt/1 "Bebas Neue",sans-serif;color:#0a0a0a;letter-spacing:1px}
h2{font-size:7pt;text-transform:uppercase;letter-spacing:2.4px;color:#8c8c8c;
 font-weight:500;margin:0 0 10px}
.kpi .t{border-left:2px solid #0a0a0a;padding:0 0 0 9px}
.kpi .t1{border-left:none;padding-left:0}
.kpi .l{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.4px;color:#8c8c8c}
.kpi .v{font:400 30pt/.9 "Bebas Neue",sans-serif;letter-spacing:.5px;margin-top:3px}
.kpi .hi .v{color:#e5231b}
.n{font:400 15pt/1 "Bebas Neue",sans-serif;letter-spacing:.6px;min-height:34px;
 border-bottom:2px solid #0a0a0a;padding-bottom:6px}
.big{font:400 38pt/.85 "Bebas Neue",sans-serif;letter-spacing:.5px;margin-top:9px;
 color:#e5231b}
.cap{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.4px;color:#8c8c8c;
 margin-top:3px}
.tr{height:3px;background:#ebebeb;margin:10px 0 7px}.tr i{background:#0a0a0a}
.kv{font-size:8.5pt;border-top:1px solid #ebebeb}.kv span{color:#8c8c8c}
th{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.4px;color:#8c8c8c;
 font-weight:500;padding:0 8px 7px;border-bottom:2px solid #0a0a0a}
td{padding:7px 8px;border-bottom:1px solid #ebebeb;font-size:9.5pt}
td:first-child{font:400 12pt "Bebas Neue",sans-serif;letter-spacing:.5px}
tfoot td{border-top:2px solid #0a0a0a;border-bottom:none;font-weight:700}
.sq{display:none}
.foot{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.6px;color:#8c8c8c;
 border-top:1px solid #ebebeb;padding-top:7px}
''')

# ── 10. Brutalism (raw) ───────────────────────────────────────────────────────
add('10-brutalism', 'Brutalism', 'сырой документ, моноширинный, без украшений',
    F['mono'], '12mm', '''
body{background:#fff;color:#000;font-family:"IBM Plex Mono",monospace;font-size:8.5pt}
header{border:2px solid #000;padding:9px 11px;margin-bottom:14px}
h1{font-size:15pt;font-weight:700;text-transform:uppercase;letter-spacing:-.4px}
.s{font-size:7.5pt;text-transform:uppercase;margin-top:3px}
.hr{font-size:7.5pt;text-transform:uppercase}.hr b{font-size:10pt}
h2{font-size:8pt;font-weight:700;text-transform:uppercase;margin:0 0 7px}
h2::before{content:"// "}
.kpi{gap:0;border:2px solid #000}
.kpi .t{padding:7px 9px;border-left:1px solid #000}
.kpi .t1{border-left:none}
.kpi .l{font-size:6.5pt;text-transform:uppercase}
.kpi .v{font-size:14pt;font-weight:700;margin-top:2px}
.kpi .hi{background:#000;color:#fff}
.cards{gap:0;border:2px solid #000}
.c{padding:8px 10px;border-left:1px solid #000}
.c1{border-left:none}
.n{font-size:9pt;font-weight:700;text-transform:uppercase;min-height:24px}
.big{font-size:17pt;font-weight:700;margin-top:3px}
.cap{font-size:6.5pt;text-transform:uppercase}
.tr{height:9px;border:1px solid #000;margin:7px 0 6px}.tr i{background:#000}
.kv{font-size:8pt;border-top:1px dotted #000}
table{border:2px solid #000}
th{font-size:6.5pt;text-transform:uppercase;font-weight:700;padding:6px 8px;
 border-bottom:2px solid #000}
td{padding:5px 8px;border-bottom:1px dotted #000;font-size:8.5pt}
tfoot td{background:#000;color:#fff;font-weight:700;border:none}
.sq{display:none}
.foot{font-size:6.5pt;text-transform:uppercase;border-top:2px solid #000;padding-top:6px}
''')

# ── 11. Flat Design ───────────────────────────────────────────────────────────
add('11-flat', 'Flat Design', 'плоско, без теней, ровные плашки',
    F['inter'], '10mm', '''
body{background:#fff;color:#2c3e50;font-family:Inter,sans-serif}
header{background:#2c3e50;color:#fff;padding:13px 15px;margin-bottom:12px}
h1{font-size:16pt;font-weight:700;letter-spacing:-.4px}
.s{font-size:8pt;opacity:.7;margin-top:2px}
.hr{font-size:8pt;opacity:.75}.hr b{font-size:11pt;opacity:1}
h2{font-size:8pt;text-transform:uppercase;letter-spacing:1.2px;color:#95a5a6;
 font-weight:600;margin:0 0 8px}
.kpi .t{padding:10px 12px;background:#ecf0f1}
.kpi .t2{background:#1abc9c;color:#fff}.kpi .t3{background:#3498db;color:#fff}
.kpi .l{font-size:7pt;text-transform:uppercase;letter-spacing:.8px;opacity:.75}
.kpi .v{font-size:17pt;font-weight:700;letter-spacing:-.8px;margin-top:2px}
.c{padding:11px 13px;background:#ecf0f1;border-top:5px solid var(--c)}
''' + cards_colors(['#3498db', '#e67e22', '#1abc9c', '#9b59b6']) + '''
.n{font-size:10pt;font-weight:600;min-height:26px}
.big{font-size:19pt;font-weight:700;color:var(--c);letter-spacing:-1px}
.cap{font-size:7pt;color:#95a5a6;text-transform:uppercase;letter-spacing:.8px}
.tr{height:6px;background:#fff;margin:9px 0 7px}.tr i{background:var(--c)}
.kv{font-size:8.5pt}.kv span{color:#95a5a6}
th{font-size:7pt;text-transform:uppercase;letter-spacing:.8px;color:#95a5a6;
 font-weight:600;padding:0 9px 7px;border-bottom:3px solid #ecf0f1}
td{padding:7px 9px;border-bottom:1px solid #ecf0f1;font-size:9pt}
td:first-child{font-weight:600}
tfoot td{background:#2c3e50;color:#fff;font-weight:700;border:none}
.sq{width:9px;height:9px;background:var(--c);margin-right:8px}
.foot{font-size:7.5pt;color:#95a5a6}
''')

# ── 12. Minimalist Monochrome ─────────────────────────────────────────────────
add('12-monochrome', 'Minimalist Monochrome', 'только серая шкала, воздух',
    F['manrope'], '15mm', '''
body{background:#fff;color:#1c1c1c;font-family:Manrope,sans-serif;font-size:9pt}
header{padding-bottom:14px;margin-bottom:24px;border-bottom:1px solid #e8e8e8;
 align-items:flex-end}
h1{font-size:19pt;font-weight:800;letter-spacing:-.8px}
.s{font-size:8pt;color:#9b9b9b;margin-top:4px}
.hr{font-size:8pt;color:#9b9b9b}.hr b{font-size:10.5pt;color:#1c1c1c;font-weight:700}
h2{font-size:7.5pt;text-transform:uppercase;letter-spacing:1.6px;color:#bdbdbd;
 font-weight:700;margin:0 0 12px}
section{margin-bottom:24px}
.kpi{gap:0}
.kpi .t{padding:0 16px;border-left:1px solid #e8e8e8}
.kpi .t1{border-left:none;padding-left:0}
.kpi .l{font-size:7pt;color:#9b9b9b;text-transform:uppercase;letter-spacing:1px}
.kpi .v{font-size:17pt;font-weight:800;letter-spacing:-1px;margin-top:4px}
.cards{gap:16px}
.n{font-size:10pt;font-weight:700;min-height:26px}
.big{font-size:20pt;font-weight:800;letter-spacing:-1.2px;margin-top:5px}
.cap{font-size:7pt;color:#9b9b9b;text-transform:uppercase;letter-spacing:1px}
.tr{height:2px;background:#ededed;margin:12px 0 9px}.tr i{background:#1c1c1c}
.kv{font-size:8.5pt;padding:3px 0}.kv span{color:#9b9b9b}
th{font-size:7pt;text-transform:uppercase;letter-spacing:1px;color:#bdbdbd;
 font-weight:700;padding:0 10px 9px;border-bottom:1px solid #1c1c1c}
td{padding:8px 10px;border-bottom:1px solid #f2f2f2;font-size:9pt}
td:first-child{font-weight:600}
tfoot td{border-top:1px solid #1c1c1c;border-bottom:none;font-weight:800}
.sq{display:none}
.foot{font-size:7pt;color:#bdbdbd;border-top:1px solid #f2f2f2;padding-top:9px}
''')

# ── 13. Financial Dashboard ───────────────────────────────────────────────────
add('13-financial', 'Financial Dashboard', 'биржевая плотность, зелёный-красный',
    F['plex'], '8mm', '''
body{background:#fff;color:#111827;font-family:"IBM Plex Sans",sans-serif;font-size:9pt}
header{border-bottom:2px solid #111827;padding-bottom:8px;margin-bottom:12px}
h1{font-size:14pt;font-weight:700;letter-spacing:-.4px}
.s{font-size:7.5pt;color:#6b7280;margin-top:2px}
.hr{font-size:7.5pt;color:#6b7280}.hr b{font-size:10.5pt;color:#111827}
h2{font-size:7pt;text-transform:uppercase;letter-spacing:1.2px;color:#6b7280;
 font-weight:700;margin:0 0 7px;border-bottom:1px solid #e5e7eb;padding-bottom:4px}
section{margin-bottom:12px}
.kpi{gap:1px;background:#e5e7eb;border:1px solid #e5e7eb}
.kpi .t{background:#fff;padding:7px 9px}
.kpi .l{font-size:6.5pt;color:#6b7280;text-transform:uppercase;letter-spacing:.7px}
.kpi .v{font-size:15pt;font-weight:700;letter-spacing:-.7px;margin-top:1px}
.kpi .t2 .v{color:#047857}.kpi .t3 .v{color:#047857}
.cards{gap:1px;background:#e5e7eb;border:1px solid #e5e7eb}
.c{background:#fff;padding:8px 10px}
''' + cards_colors(BLUE4) + '''
.n{font-size:9pt;font-weight:700;min-height:24px}
.big{font-size:15pt;font-weight:700;letter-spacing:-.6px;color:var(--c)}
.cap{font-size:6.5pt;color:#6b7280;text-transform:uppercase;letter-spacing:.7px}
.tr{height:4px;background:#f3f4f6;margin:7px 0 6px}.tr i{background:var(--c)}
.kv{font-size:8pt;padding:1.5px 0}.kv span{color:#6b7280}
th{font-size:6.5pt;text-transform:uppercase;letter-spacing:.7px;color:#6b7280;
 font-weight:700;padding:0 8px 5px;border-bottom:1.5px solid #111827}
td{padding:4.5px 8px;border-bottom:1px solid #f3f4f6;font-size:8.5pt}
td:first-child{font-weight:600}
tbody tr:nth-child(odd){background:#fafafa}
tfoot td{border-top:1.5px solid #111827;border-bottom:none;font-weight:700;
 background:#f0fdf4}
.sq{width:3px;height:11px;background:var(--c);margin-right:7px;vertical-align:-1px}
.foot{font-size:7pt;color:#9ca3af;border-top:1px solid #e5e7eb;padding-top:5px}
''')

# ── 14. Data-Dense Dashboard ──────────────────────────────────────────────────
add('14-data-dense', 'Data-Dense Dashboard', 'максимум цифр на минимуме места',
    F['inter'], '7mm', '''
body{background:#f7f8fa;color:#0f1115;font-family:Inter,sans-serif;font-size:8.5pt}
header{background:#fff;border:1px solid #dfe3e8;padding:8px 10px;margin-bottom:7px}
h1{font-size:12.5pt;font-weight:700;letter-spacing:-.3px}
.s{font-size:7pt;color:#6b7280}
.hr{font-size:7pt;color:#6b7280}.hr b{font-size:9.5pt;color:#0f1115}
h2{font-size:6.5pt;text-transform:uppercase;letter-spacing:1px;color:#6b7280;
 font-weight:700;margin:0 0 5px}
section{margin-bottom:9px}
.kpi{gap:5px}
.kpi .t{background:#fff;border:1px solid #dfe3e8;padding:6px 8px}
.kpi .hi{border-color:#2563eb}
.kpi .l{font-size:6pt;color:#6b7280;text-transform:uppercase;letter-spacing:.6px}
.kpi .v{font-size:13pt;font-weight:700;letter-spacing:-.6px}
.kpi .hi .v{color:#2563eb}
.cards{gap:5px}
.c{background:#fff;border:1px solid #dfe3e8;border-top:2px solid var(--c);padding:7px 9px}
''' + cards_colors(BLUE4) + '''
.n{font-size:8.5pt;font-weight:700;min-height:22px}
.big{font-size:13pt;font-weight:700;color:var(--c);letter-spacing:-.5px}
.cap{font-size:6pt;color:#6b7280;text-transform:uppercase;letter-spacing:.6px}
.tr{height:3px;background:#eef1f5;margin:6px 0 5px}.tr i{background:var(--c)}
.kv{font-size:7.5pt;padding:1px 0}.kv span{color:#6b7280}
table{background:#fff;border:1px solid #dfe3e8}
th{font-size:6pt;text-transform:uppercase;letter-spacing:.6px;color:#6b7280;
 font-weight:700;padding:6px 8px 4px;border-bottom:1px solid #dfe3e8}
td{padding:4px 8px;border-bottom:1px solid #f1f3f6;font-size:8pt}
td:first-child{font-weight:600}
tfoot td{border-top:1.5px solid #0f1115;border-bottom:none;font-weight:700}
.sq{width:6px;height:6px;background:var(--c);margin-right:6px}
.foot{font-size:6.5pt;color:#9aa3af}
''')

# ── 15. Aurora UI ─────────────────────────────────────────────────────────────
add('15-aurora', 'Aurora UI', 'размытые цветные пятна, светлое стекло',
    F['outfit'], '10mm', '''
body{color:#1b1b2f;font-family:Outfit,sans-serif;
 background:
  radial-gradient(620px 320px at 8% -4%, #c7d2fe 0%, transparent 62%),
  radial-gradient(540px 300px at 96% 6%, #fbcfe8 0%, transparent 60%),
  radial-gradient(640px 360px at 50% 104%, #bbf7d0 0%, transparent 62%), #fafaff;
 -webkit-print-color-adjust:exact}
header{background:rgba(255,255,255,.62);border:1px solid rgba(255,255,255,.9);
 border-radius:18px;padding:13px 16px;margin-bottom:11px}
h1{font-size:17pt;font-weight:800;letter-spacing:-.7px}
.s{font-size:8pt;color:#5b5b77;margin-top:2px}
.hr{font-size:8pt;color:#5b5b77}.hr b{font-size:11pt;color:#1b1b2f}
h2{font-size:7.5pt;text-transform:uppercase;letter-spacing:1.3px;color:#6b6b8c;
 font-weight:600;margin:0 0 8px;padding-left:4px}
.kpi .t{background:rgba(255,255,255,.62);border:1px solid rgba(255,255,255,.9);
 border-radius:15px;padding:11px 13px}
.kpi .hi{background:rgba(255,255,255,.85)}
.kpi .l{font-size:7pt;color:#6b6b8c;text-transform:uppercase;letter-spacing:.8px}
.kpi .v{font-size:17pt;font-weight:800;letter-spacing:-1px;margin-top:2px}
.kpi .hi .v{color:#5b21b6}
.c{background:rgba(255,255,255,.66);border:1px solid rgba(255,255,255,.9);
 border-radius:15px;padding:12px 14px}
''' + cards_colors(['#4338ca', '#db2777', '#0e7490', '#7c3aed']) + '''
.n{font-size:10pt;font-weight:600;min-height:26px}
.big{font-size:20pt;font-weight:800;color:var(--c);letter-spacing:-1.2px}
.cap{font-size:7pt;color:#6b6b8c;text-transform:uppercase;letter-spacing:.8px}
.tr{height:6px;border-radius:99px;background:rgba(27,27,47,.08);margin:9px 0 7px}
.tr i{background:var(--c);border-radius:99px}
.kv{font-size:8.5pt}.kv span{color:#6b6b8c}
table{background:rgba(255,255,255,.66);border:1px solid rgba(255,255,255,.9);
 border-radius:15px;overflow:hidden}
th{font-size:7pt;text-transform:uppercase;letter-spacing:.8px;color:#6b6b8c;
 font-weight:600;padding:11px 14px 8px}
td{padding:7px 14px;border-top:1px solid rgba(27,27,47,.07);font-size:9pt}
td:first-child{font-weight:600}
tfoot td{font-weight:800;border-top:1.5px solid rgba(27,27,47,.25)}
.sq{width:8px;height:8px;border-radius:99px;background:var(--c);margin-right:8px}
.foot{font-size:7.5pt;color:#6b6b8c;padding-left:4px}
''')

# ── 16. Gradient Mesh ─────────────────────────────────────────────────────────
add('16-gradient-mesh', 'Gradient Mesh', 'градиентные карточки, насыщенный цвет',
    F['outfit'], '9mm', '''
body{background:#f6f7fb;color:#0e1020;font-family:Outfit,sans-serif;
 -webkit-print-color-adjust:exact}
header{background:linear-gradient(110deg,#4f46e5,#9333ea 48%,#db2777);color:#fff;
 border-radius:16px;padding:14px 16px;margin-bottom:11px}
h1{font-size:17pt;font-weight:800;letter-spacing:-.7px}
.s{font-size:8pt;opacity:.82;margin-top:2px}
.hr{font-size:8pt;opacity:.85}.hr b{font-size:11pt;opacity:1}
h2{font-size:7.5pt;text-transform:uppercase;letter-spacing:1.3px;color:#6b7280;
 font-weight:600;margin:0 0 8px;padding-left:4px}
.kpi .t{background:#fff;border-radius:14px;padding:11px 13px;border:1px solid #e9ebf3}
.kpi .t2{background:linear-gradient(135deg,#6366f1,#a855f7);color:#fff;border:none}
.kpi .t3{background:linear-gradient(135deg,#0ea5e9,#2563eb);color:#fff;border:none}
.kpi .l{font-size:7pt;text-transform:uppercase;letter-spacing:.8px;opacity:.65}
.kpi .v{font-size:17pt;font-weight:800;letter-spacing:-1px;margin-top:2px}
.c{border-radius:14px;padding:12px 14px;color:#fff;background:var(--g)}
.c1{--g:linear-gradient(135deg,#2563eb,#4f46e5)}
.c2{--g:linear-gradient(135deg,#f97316,#db2777)}
.c3{--g:linear-gradient(135deg,#0891b2,#0ea5e9)}
.c4{--g:linear-gradient(135deg,#7c3aed,#a855f7)}
''' + cards_colors(BLUE4) + '''
.n{font-size:10pt;font-weight:600;min-height:26px;opacity:.95}
.big{font-size:20pt;font-weight:800;letter-spacing:-1.2px}
.cap{font-size:7pt;opacity:.75;text-transform:uppercase;letter-spacing:.8px}
.tr{height:6px;border-radius:99px;background:rgba(255,255,255,.3);margin:9px 0 7px}
.tr i{background:#fff;border-radius:99px}
.kv{font-size:8.5pt}.kv span{opacity:.78}
table{background:#fff;border:1px solid #e9ebf3;border-radius:14px;overflow:hidden}
th{font-size:7pt;text-transform:uppercase;letter-spacing:.8px;color:#6b7280;
 font-weight:600;padding:11px 14px 8px}
td{padding:7px 14px;border-top:1px solid #f1f2f7;font-size:9pt}
td:first-child{font-weight:600}
tfoot td{font-weight:800;border-top:1.5px solid #0e1020}
.sq{width:8px;height:8px;border-radius:99px;background:var(--c);margin-right:8px}
.foot{font-size:7.5pt;color:#9ca3af;padding-left:4px}
''')

# ── 17. Claymorphism ──────────────────────────────────────────────────────────
add('17-clay', 'Claymorphism', 'пухлые пластилиновые плашки, мягкие тени',
    F['nunito'], '10mm', '''
body{background:#eef0ff;color:#2b2b45;font-family:Nunito,sans-serif;
 -webkit-print-color-adjust:exact}
header{background:#fff;border-radius:26px;padding:15px 18px;margin-bottom:12px;
 box-shadow:0 9px 0 #d9ddfb}
h1{font-size:17pt;font-weight:900;letter-spacing:-.5px}
.s{font-size:8pt;color:#8186b5;margin-top:2px}
.hr{font-size:8pt;color:#8186b5}.hr b{font-size:11pt;color:#2b2b45}
h2{font-size:8pt;text-transform:uppercase;letter-spacing:1.2px;color:#8186b5;
 font-weight:700;margin:0 0 9px;padding-left:6px}
.kpi{gap:10px}
.kpi .t{background:#fff;border-radius:22px;padding:12px 14px;box-shadow:0 7px 0 #d9ddfb}
.kpi .t2{background:#ffd6e7;box-shadow:0 7px 0 #f3b5cf}
.kpi .t3{background:#d4f3e0;box-shadow:0 7px 0 #add9bf}
.kpi .l{font-size:7pt;text-transform:uppercase;letter-spacing:.9px;color:#8186b5}
.kpi .v{font-size:17pt;font-weight:900;letter-spacing:-.8px;margin-top:2px}
.cards{gap:10px}
.c{background:#fff;border-radius:22px;padding:13px 15px;box-shadow:0 7px 0 var(--sh)}
.c1{--sh:#c3d0fb}.c2{--sh:#fbd3b8}.c3{--sh:#b9e6ea}.c4{--sh:#dfc9f8}
''' + cards_colors(['#4461d8', '#e07b2c', '#1b93a3', '#8445d6']) + '''
.n{font-size:10pt;font-weight:700;min-height:26px}
.big{font-size:20pt;font-weight:900;color:var(--c);letter-spacing:-1.1px}
.cap{font-size:7pt;color:#8186b5;text-transform:uppercase;letter-spacing:.9px}
.tr{height:9px;border-radius:99px;background:#eef0ff;margin:10px 0 8px}
.tr i{background:var(--c);border-radius:99px}
.kv{font-size:8.5pt}.kv span{color:#8186b5}
table{background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 7px 0 #d9ddfb}
th{font-size:7pt;text-transform:uppercase;letter-spacing:.9px;color:#8186b5;
 font-weight:700;padding:12px 15px 8px}
td{padding:7px 15px;border-top:1px solid #f0f2ff;font-size:9pt}
td:first-child{font-weight:700}
tfoot td{font-weight:900;border-top:2px solid #d9ddfb}
.sq{width:9px;height:9px;border-radius:99px;background:var(--c);margin-right:8px}
.foot{font-size:7.5pt;color:#8186b5;padding-left:6px}
''')

# ── 18. E-Ink / Paper ─────────────────────────────────────────────────────────
add('18-eink', 'E-Ink / Paper', 'бумага, никакого цвета, читается как распечатка',
    F['lora'], '15mm', '''
body{background:#f7f6f2;color:#232323;font-family:Lora,Georgia,serif;font-size:9.5pt}
header{border-bottom:1px solid #232323;padding-bottom:10px;margin-bottom:20px;
 align-items:flex-end}
h1{font:600 20pt/1 Lora,serif;letter-spacing:-.4px}
.s{font:400 8pt/1 Archivo,sans-serif;letter-spacing:1.6px;text-transform:uppercase;
 color:#8b8880;margin-top:5px}
.hr{font:400 8pt/1.5 Archivo,sans-serif;letter-spacing:1px;text-transform:uppercase;
 color:#8b8880}
.hr b{font:600 11pt Lora,serif;color:#232323;letter-spacing:0;text-transform:none}
h2{font:400 7.5pt/1 Archivo,sans-serif;letter-spacing:2px;text-transform:uppercase;
 color:#8b8880;margin:0 0 11px}
section{margin-bottom:20px}
.kpi{gap:0;border-top:1px solid #232323;border-bottom:1px solid #232323}
.kpi .t{padding:9px 13px;border-left:1px dotted #c9c6bd}
.kpi .t1{border-left:none;padding-left:0}
.kpi .l{font:400 6.5pt/1 Archivo,sans-serif;letter-spacing:1.3px;
 text-transform:uppercase;color:#8b8880;margin-top:4px}
.kpi .v{font:600 17pt/1 Lora,serif;letter-spacing:-.6px}
.cards{gap:14px}
.n{font:600 10.5pt/1.15 Lora,serif;border-bottom:1px solid #232323;padding-bottom:5px;
 min-height:30px}
.big{font:600 20pt/1 Lora,serif;letter-spacing:-.8px;margin-top:8px}
.cap{font:400 6.5pt/1 Archivo,sans-serif;letter-spacing:1.2px;text-transform:uppercase;
 color:#8b8880;margin-top:3px}
.tr{height:3px;background:#e2dfd7;margin:10px 0 7px}.tr i{background:#232323}
.kv{font-size:9pt;border-top:1px dotted #c9c6bd}.kv span{color:#8b8880}
th{font:400 6.5pt/1 Archivo,sans-serif;letter-spacing:1.3px;text-transform:uppercase;
 color:#8b8880;padding:0 9px 7px;border-bottom:1px solid #232323}
td{padding:7px 9px;border-bottom:1px dotted #c9c6bd;font-size:9.5pt}
tfoot td{border-top:1px solid #232323;border-bottom:none;font-weight:600}
.sq{display:none}
.foot{font:400 6.5pt/1.4 Archivo,sans-serif;letter-spacing:1.1px;text-transform:uppercase;
 color:#8b8880;border-top:1px solid #232323;padding-top:8px}
''')

# ── 19. Y2K Aesthetic ─────────────────────────────────────────────────────────
add('19-y2k', 'Y2K Aesthetic', 'нулевые: хром, лавандовый, пузатые формы',
    F['syne'], '10mm', '''
body{background:#eaf2ff;color:#13123b;font-family:Syne,sans-serif;
 -webkit-print-color-adjust:exact}
header{background:linear-gradient(100deg,#b9c6ff,#e3d4ff 50%,#c9f0ff);
 border:2px solid #13123b;border-radius:22px;padding:13px 16px;margin-bottom:12px}
h1{font-size:18pt;font-weight:800;letter-spacing:-.6px;text-transform:uppercase}
.s{font-size:7.5pt;font-weight:600;text-transform:uppercase;letter-spacing:1.8px}
.hr{font-size:7.5pt;text-transform:uppercase;letter-spacing:1px}.hr b{font-size:11pt}
h2{font-size:8pt;font-weight:800;text-transform:uppercase;letter-spacing:1.8px;
 margin:0 0 9px;display:inline-block;background:#13123b;color:#eaf2ff;
 border-radius:99px;padding:3px 12px}
.kpi .t{background:#fff;border:2px solid #13123b;border-radius:18px;padding:10px 12px}
.kpi .t2{background:linear-gradient(140deg,#d8c6ff,#b3d4ff)}
.kpi .t3{background:linear-gradient(140deg,#c9f0ff,#d8ffe9)}
.kpi .l{font-size:6.5pt;font-weight:600;text-transform:uppercase;letter-spacing:1.2px}
.kpi .v{font-size:17pt;font-weight:800;letter-spacing:-1px;margin-top:2px}
.c{background:#fff;border:2px solid #13123b;border-radius:18px;padding:11px 13px}
''' + cards_colors(['#3b5bdb', '#e8590c', '#0c8599', '#7048e8']) + '''
.n{font-size:9.5pt;font-weight:700;text-transform:uppercase;min-height:26px;
 line-height:1.1}
.big{font-size:19pt;font-weight:800;color:var(--c);letter-spacing:-1.1px;margin-top:3px}
.cap{font-size:6.5pt;font-weight:600;text-transform:uppercase;letter-spacing:1.2px}
.tr{height:8px;border:2px solid #13123b;border-radius:99px;background:#fff;
 margin:9px 0 7px}
.tr i{background:var(--c);border-radius:99px}
.kv{font-size:8.5pt;border-top:1px solid #dfe3f5}
table{background:#fff;border:2px solid #13123b;border-radius:18px;overflow:hidden}
th{font-size:6.5pt;font-weight:800;text-transform:uppercase;letter-spacing:1.2px;
 padding:10px 13px 7px;border-bottom:2px solid #13123b}
td{padding:6px 13px;border-bottom:1px solid #e6eaf7;font-size:9pt}
td:first-child{font-weight:700}
tfoot td{background:linear-gradient(100deg,#d8c6ff,#b3d4ff);font-weight:800;
 border-top:2px solid #13123b;border-bottom:none}
.sq{width:9px;height:9px;border-radius:99px;background:var(--c);
 border:1.5px solid #13123b;margin-right:7px}
.foot{font-size:7pt;font-weight:600;text-transform:uppercase;letter-spacing:1.2px}
''')

# ── 20. Exaggerated Minimalism ────────────────────────────────────────────────
add('20-exaggerated', 'Exaggerated Minimalism', 'почти пусто, но одна цифра во всю ширину',
    F['inter'], '16mm', '''
body{background:#fff;color:#000;font-family:Inter,sans-serif;font-size:9pt}
header{margin-bottom:34px;align-items:flex-start}
h1{font-size:11pt;font-weight:600;letter-spacing:-.2px}
.s{font-size:7.5pt;color:#a0a0a0;margin-top:3px}
.hr{font-size:7.5pt;color:#a0a0a0}.hr b{font-size:9pt;color:#000;font-weight:500}
h2{font-size:7pt;text-transform:uppercase;letter-spacing:2.2px;color:#c4c4c4;
 font-weight:500;margin:0 0 16px}
section{margin-bottom:34px}
.kpi{gap:0}
.kpi .t{padding-right:18px}
.kpi .l{font-size:6.5pt;color:#a0a0a0;text-transform:uppercase;letter-spacing:1.3px}
.kpi .v{font-size:15pt;font-weight:500;letter-spacing:-.9px;margin-top:5px}
.kpi .t2 .v{font-size:40pt;font-weight:300;letter-spacing:-2.6px;line-height:.9}
.kpi .t3 .v{font-size:26pt;font-weight:300;letter-spacing:-1.6px}
.cards{gap:22px}
.n{font-size:9pt;font-weight:500;color:#a0a0a0;min-height:24px}
.big{font-size:26pt;font-weight:300;letter-spacing:-1.7px;line-height:1}
.cap{font-size:6.5pt;color:#c4c4c4;text-transform:uppercase;letter-spacing:1.3px;
 margin-top:4px}
.tr{height:1px;background:#ededed;margin:16px 0 10px}.tr i{background:#000}
.kv{font-size:8.5pt;padding:3px 0}.kv span{color:#a0a0a0}
th{font-size:6.5pt;text-transform:uppercase;letter-spacing:1.3px;color:#c4c4c4;
 font-weight:500;padding:0 12px 11px}
td{padding:10px 12px;border-top:1px solid #f4f4f4;font-size:9pt}
tfoot td{border-top:1px solid #000;font-weight:600}
.sq{display:none}
.foot{font-size:6.5pt;color:#c4c4c4;letter-spacing:.6px}
''')
