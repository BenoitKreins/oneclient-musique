#!/usr/bin/env python3
"""Construit l'outil musique : src/ -> public/index.html, la page servie par Hostinger (voir README, « Publier »)."""
import os
R = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(R, 'src'); D = os.path.join(R, 'public')
read = lambda p: open(p, encoding='utf8').read()
ver, date = read(os.path.join(S, 'VERSION')).split()
tag = f'Outil musique OneClient {ver} du {date}'

t = read(os.path.join(S, 'template.html'))
for marker, name in [('/*FONTS*/', 'fonts.css'), ('/*ENGINE*/', 'engine.js'), ('/*UNZIP*/', 'unzip.js'), ('/*UI*/', 'ui.js')]:
    t = t.replace(marker, read(os.path.join(S, name)))
t = f'<meta name="version" content="{tag}">\n' + t
i = t.index('</style>')
page = ('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        + t[:i] + '\n/* Standalone page reset */\nhtml { -webkit-text-size-adjust: 100%; }\nbody { margin: 0; }\nimg { max-width: 100%; }\n[hidden] { display: none !important; }\n:root { padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }\n</style>\n</head>\n<body>\n'
        + t[i + len('</style>'):].lstrip('\n') + '\n</body>\n</html>\n')
os.makedirs(D, exist_ok=True)
open(os.path.join(D, 'index.html'), 'w', encoding='utf8').write(page)
print('public/index.html', len(page), 'octets,', tag)
