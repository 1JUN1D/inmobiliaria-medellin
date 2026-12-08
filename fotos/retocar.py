"""Guarda y verifica las ediciones producidas con ImageGen en este chat.

No regenera imágenes: la generación se realiza con la herramienta integrada.
Uso: python fotos/retocar.py guardar NOMBRE ARCHIVO_GENERADO
     python fotos/retocar.py revisar
"""
from pathlib import Path
from PIL import Image, ImageOps, ImageCms, ImageDraw
import sys, json, csv, hashlib

BASE = Path(__file__).resolve().parent
PROFILE = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()

def guardar(name, source):
    assert Path(name).name == name
    original = Image.open(BASE / 'originales' / name)
    edited = Image.open(source).convert('RGB')
    edited = edited.resize(original.size, Image.Resampling.LANCZOS)
    dest = BASE / 'retocadas' / name
    edited.save(dest, 'JPEG', quality=95, subsampling=0, icc_profile=PROFILE)
    with Image.open(dest) as saved:
        assert saved.size == original.size
        assert saved.getexif().get(274, 1) == 1
    record = dict(nombre=name, fuente=str(source), dimensiones=list(original.size),
                  metodo='ImageGen; estilo aprobado por el usuario', calidad=95)
    with (BASE / 'revision' / 'generaciones.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(record, ensure_ascii=False) + '\n')
    print('Guardada ' + name, flush=True)

def revisar():
    import numpy as np
    import cv2
    from skimage.metrics import structural_similarity
    inventory = json.loads((BASE/'revision'/'inventario.json').read_text())
    rows = []
    pairs = []
    for entry in inventory:
        name = entry['name']
        src = BASE/'originales'/name
        current_hash = hashlib.sha256(src.read_bytes()).hexdigest()
        intact = current_hash == entry['sha256']
        target = BASE/'retocadas'/name
        if not target.exists():
            continue
        a, b = Image.open(src).convert('RGB'), Image.open(target).convert('RGB')
        assert b.size == a.size, name
        aa, bb = np.asarray(a), np.asarray(b)
        ga = cv2.cvtColor(aa, cv2.COLOR_RGB2GRAY).astype(float)/255
        gb = cv2.cvtColor(bb, cv2.COLOR_RGB2GRAY).astype(float)/255
        matched = np.clip(gb + ga.mean() - gb.mean(), 0, 1)
        row = dict(nombre=name, ancho=b.width, alto=b.height,
                   originales_intactos=intact, dimensiones_identicas=True,
                   dimensiones_inventario=str(entry['size']),
                   dimensiones_original_actual=str(list(a.size)),
                   sha256_inventario=entry['sha256'], sha256_original_actual=current_hash,
                   metodo='generacion_aprobada',
                   ssim_exposicion_igualada=round(float(structural_similarity(ga, matched, data_range=1)),4),
                   geometria_grados='no medible: edicion generativa',
                   controles_no_generativos='no aplicables al metodo aprobado')
        for prefix, arr, gray in [('original',aa,ga),('retocada',bb,gb)]:
            row[prefix+'_luminancia_media']=round(float(gray.mean()*255),3)
            row[prefix+'_negro_pct']=round(float(np.mean(np.max(arr,axis=2)<=2)*100),3)
            row[prefix+'_blanco_pct']=round(float(np.mean(np.min(arr,axis=2)>=253)*100),3)
            row[prefix+'_saturacion_media']=round(float(cv2.cvtColor(arr,cv2.COLOR_RGB2HSV)[:,:,1].mean()),3)
        rows.append(row)
        thumbs=[]
        for im in [a,b]:
            thumbs.append(im.resize((600,round(im.height*600/im.width)),Image.Resampling.LANCZOS))
        height=max(im.height for im in thumbs)+32
        pair=Image.new('RGB',(1200,height),'white')
        draw=ImageDraw.Draw(pair)
        draw.text((8,8),name+' - ORIGINAL',fill='black')
        draw.text((608,8),name+' - RETOCADA',fill='black')
        for i,im in enumerate(thumbs): pair.paste(im,(600*i,32))
        pairs.append(pair)
        if len(pairs)==6 or entry==inventory[-1]:
            page=Image.new('RGB',(1200,sum(p.height for p in pairs)),'white')
            y=0
            for p in pairs: page.paste(p,(0,y)); y+=p.height
            page.save(BASE/('comparacion-%02d.jpg'%((len(rows)-1)//6+1)),quality=90)
            pairs=[]
    if rows:
        with (BASE/'retoque-log.csv').open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    print(json.dumps(dict(total=len(inventory),retocadas=len(rows),
                          originales_intactos=sum(r['originales_intactos'] for r in rows),
                          originales_cambiados=[r['nombre'] for r in rows if not r['originales_intactos']])))

if __name__=='__main__':
    if sys.argv[1]=='guardar': guardar(sys.argv[2],sys.argv[3])
    elif sys.argv[1]=='revisar': revisar()
