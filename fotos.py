"""Regenera las fotos del sitio (assets/img/inmuebles/*.webp y assets/data/fotos.json).

Fuente: fotos/retocadas/<código>_<n>.jpg si existe, si no fotos/originales/<código>_<n>.jpg.
Las retocadas deben tener EXACTAMENTE el mismo nombre y el mismo tamaño en píxeles que la original.

Uso:  pip install pillow   (una vez)
      python fotos.py
      python build.py       (vuelve a generar index.html y las páginas de detalle)
"""
import json, os, sys
from pathlib import Path
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent
ORIG, RET = RAIZ / 'fotos' / 'originales', RAIZ / 'fotos' / 'retocadas'
OUT, DATA = RAIZ / 'assets' / 'img' / 'inmuebles', RAIZ / 'assets' / 'data' / 'fotos.json'
ANCHOS = (480, 900, 1600)

OUT.mkdir(parents=True, exist_ok=True)
dims, usadas, avisos = {}, 0, []
for src in sorted(ORIG.glob('*.jpg')):
    clave = src.stem
    ret = RET / src.name
    fuente = ret if ret.exists() else src
    im = ImageOps.exif_transpose(Image.open(fuente)).convert('RGB')
    if fuente is ret:
        usadas += 1
        o = Image.open(src).size
        if im.size != o:
            avisos.append(f'{src.name}: la retocada mide {im.size} y la original {o}; se usa igual, pero revísala')
    w, h = im.size
    dims[clave] = [w, h]
    for a in ANCHOS:
        # 480 siempre; 900 para toda foto mayor de 480 px (al ancho natural si mide menos de 900); 1600 solo si la foto lo tiene
        if a == 480 or (a == 900 and w > 480) or w >= a:
            v = im if w <= a else im.resize((a, round(h * a / w)), Image.LANCZOS)
            v.save(OUT / f'{clave}_{a}.webp', 'WEBP', quality=82 if a >= 900 else 80, method=6)
DATA.write_text(json.dumps(dims, ensure_ascii=False, indent=0), encoding='utf-8')
print(f'{len(dims)} fotos → {OUT.relative_to(RAIZ)} ({usadas} retocadas, {len(dims) - usadas} originales)')
for a in avisos: print('AVISO', a)
if usadas == 0: print('No hay nada en fotos/retocadas/: se regeneraron las originales.')
