# -*- coding: utf-8 -*-
"""Genera index.html a partir de assets/data/inmuebles.json, fotos.json y rio.json.
Uso: python build.py   (desde la raíz del proyecto)"""
import json, html, math, urllib.parse, pathlib

ROOT = pathlib.Path(__file__).parent
L = json.load(open(ROOT / 'assets/data/inmuebles.json', encoding='utf-8'))
FOTOS = json.load(open(ROOT / 'assets/data/fotos.json'))
RIO = json.load(open(ROOT / 'assets/data/rio.json'))

WA = '573003852496'
TEL = '+57 300 385 2496'
MAIL = 'habitarpropiedadraiz@gmail.com'
IG = 'https://www.instagram.com/habitar_propiedadr/'
SITE = 'https://habitarpropiedadraiz.dondeseria.com/'

def e(s): return html.escape(str(s), quote=True)

def cop(n):
    return '$' + f'{n:,}'.replace(',', '.')

def m2(a):
    s = f'{a:,.2f}'.rstrip('0').rstrip('.').replace(',', 'X').replace('.', ',').replace('X', '.')
    return s + ' m²'

def wa(msg):
    return f'https://wa.me/{WA}?text={urllib.parse.quote(msg)}'

def wa_inm(r):
    return wa(f"Hola, vi en la web de Habitar el {r['nombre']} en {r['ciudad']} (código {r['code']}, {cop(r['precio'])}) y quiero más información.")

WA_GEN = wa('Hola, vi la web de Habitar Propiedad Raíz y quiero información sobre inmuebles en venta.')
WA_VENDER = wa('Hola, quiero vender o permutar mi inmueble y me gustaría hablar con un asesor de Habitar.')

# ---------- Google Ads: conversión 'Clic a WhatsApp' en TODO el sitio (índice, fichas y landings) ----------
ADS_ID = 'AW-17870251985'            # ID de la cuenta de Google Ads
ADS_CONV = 'AW-17870251985/TVtECOeT8MgdENHPmclC'  # etiqueta de la conversión "Clic a WhatsApp"

CONV_JS = f'''<!-- Google Ads · etiqueta global y conversión "Clic a WhatsApp" (todos los botones [data-wa]) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={ADS_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{ADS_ID}');</script>
<script>
window.WA_CONV = '{ADS_CONV}';
function contactoWhatsApp(url) {{
  var hecho = false;
  function ir() {{ if (hecho) return; hecho = true; window.location.href = url; }}
  if (typeof gtag === 'function' && !/X{{4}}/.test(window.WA_CONV)) {{
    gtag('event', 'conversion', {{ send_to: window.WA_CONV, event_callback: ir }});
    setTimeout(ir, 800);
  }} else {{ ir(); }}
  return false;
}}
document.addEventListener('click', function (ev) {{
  var a = ev.target.closest('[data-wa]'); if (!a) return;
  ev.preventDefault(); contactoWhatsApp(a.getAttribute('data-wa'));
}});
</script>'''

def _wa_attr(url):
    return f'href="#contacto" data-wa="{url}"'

def _sin_wa_directo(html_str, url):
    """Convierte los botones de WhatsApp del nav/pie en botones rastreados."""
    return html_str.replace(f'href="{url}" target="_blank" rel="noopener"', _wa_attr(url))


ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 1.8a8.2 8.2 0 1 1-4.2 15.3l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 0 1 12 3.8Zm-3.3 4.4c-.2 0-.5 0-.7.3-.3.3-1 1-1 2.4s1 2.8 1.2 3c.1.2 2 3.2 5 4.3 2.5 1 3 .8 3.5.7.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3l-2-1c-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.6.1a6.7 6.7 0 0 1-3.4-3c-.2-.3 0-.5.2-.7l.5-.6.3-.5v-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6Z"/></svg>'

BASE = ''
def img(code, i, cls='', sizes='(max-width: 767px) 100vw, 40vw', alt='', loading='lazy', prio=''):
    w, h = FOTOS[f'{code}_{i}']
    base = f'{BASE}assets/img/inmuebles/{code}_{i}'
    srcset = [f'{base}_480.webp 480w']
    if w > 480: srcset.append(f'{base}_900.webp {min(w, 900)}w')
    if w >= 1600: srcset.append(f'{base}_1600.webp 1600w')
    src = f'{base}_900.webp' if w > 480 else f'{base}_480.webp'
    cl = f' class="{cls}"' if cls else ''
    pr = f' fetchpriority="{prio}"' if prio else ''
    ld = f' loading="{loading}"' if loading else ''
    return (f'<img{cl} src="{src}" srcset="{", ".join(srcset)}" sizes="{sizes}" width="{w}" height="{h}"'
            f' alt="{e(alt)}"{ld}{pr} decoding="async">')

def cotas(r, full=True):
    li = [f'<li>Precio de venta: <span class="num">{cop(r["precio"])}</span></li>',
          f'<li><span class="num">{m2(r["area"])}</span>' + (' de tierra' if r['tipo'] == 'finca' else '') + '</li>',
          f'<li>{r["alcobas"]} alcobas · {r["banos"]} baños · ' + (f'{r["garajes"]} garaje{"s" if r["garajes"] != 1 else ""}' if r['garajes'] else 'sin parqueadero') + '</li>']
    est = 'Rural' if r['estrato'] == 'Rural' else f'Estrato {r["estrato"]}'
    piso = f' · Piso {r["piso"]}' if r['piso'] and r['tipo'] == 'apartamento' else ''
    li.append(f'<li>{est}{piso}</li>')
    if r['admin'] is None:
        pass
    elif r['admin'] == 0:
        li.append('<li>No paga administración</li>')
    else:
        li.append(f'<li>Administración: <span class="num">{cop(r["admin"])}</span> al mes</li>')
    if full:
        li.append(f'<li>Código <span class="num">{r["code"]}</span></li>')
    return '<ul class="cotas">' + ''.join(li) + '</ul>'

# ---------- v2 · claro, fotos grandes ----------
by = {r['code']: r for r in L}
ZONAS = [('Norte del valle', ['Barbosa', 'Girardota', 'Copacabana', 'Bello']), ('Medellín', ['Medellín']),
         ('Sur del valle', ['Itagüí', 'Envigado', 'Sabaneta', 'La Estrella'])]
def zona_de(r):
    for z, cs in ZONAS:
        if r['ciudad'] in cs: return z
    return ''
TIPO = {'apartamento': 'Apartamento', 'casa': 'Casa', 'finca': 'Finca'}
import unicodedata
def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()
    t = re.sub(r'[^a-zA-Z0-9]+', '-', t).strip('-').lower()
    return t
import re
def page_of(r): return f"inmuebles/{slug(r['nombre'] + ' ' + r['ciudad'])}-{r['code']}.html"
for _r in L: _r['page'] = page_of(_r)
(ROOT / 'inmuebles').mkdir(exist_ok=True)
BUILT = {'8278105': 332, '9792189': 294}
# foto de portada por inmueble (índice elegido mirando las fotos)
COVER = {'9488635': 3, '10532518': 0, '10315278': 0, '10115051': 2, '9804714': 2, '10547183': 0, '10424356': 0, '10305123': 0, '8045865': 1,
         '10305218': 0, '10281070': 0, '10631524': 2, '10608781': 4, '9792189': 0, '8278105': 1, '10525781': 0, '10019975': 4, '10020124': 2, '9298118': 4, '10417405': 0}

def datos_cortos(r):
    g = f'{r["garajes"]} garaje{"s" if r["garajes"] != 1 else ""}' if r['garajes'] else 'sin parqueadero'
    return f'{m2(r["area"])} · {r["alcobas"]} alc · {r["banos"]} baños · {g}'

def cotas_grid(r):
    est = 'Rural' if r['estrato'] == 'Rural' else f'Estrato {r["estrato"]}'
    items = [(m2(r['area']) + (' de tierra' if r['tipo'] == 'finca' else ''), 'Área'), (str(r['alcobas']), 'Alcobas'), (str(r['banos']), 'Baños'),
             (str(r['garajes']) if r['garajes'] else 'No', 'Garajes'), (est, 'Estrato')]
    if r['piso'] and r['tipo'] == 'apartamento': items.append((f'Piso {r["piso"]}', 'Piso'))
    if r['admin'] == 0: items.append(('No paga', 'Administración'))
    elif r['admin']: items.append((cop(r['admin']), 'Administración al mes'))
    items.append((r['code'], 'Código'))
    return '<div class="cotas">' + ''.join(f'<div><span class="v num">{e(v)}</span><span class="k">{e(k)}</span></div>' for v, k in items) + '</div>'

# ---------- iconos de características (trazo, 24×24) ----------
ICONOS = [
  (('cocina', 'horno', 'lavaplatos', 'barra estilo', 'extractor'), 'M4 10h16M6 10V6a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4M5 10v8a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-8M9 14h6'),
  (('balcón', 'balcon', 'terraza'), 'M3 20h18M4 20v-8M8 20v-8M12 20v-8M16 20v-8M20 20v-8M3 12h18M6 12V6l6-3 6 3v6'),
  (('patio', 'jardín', 'jardin', 'zonas verdes', 'zona verde', 'árboles', 'arboles', 'bosque', 'frutales', 'campestre', 'camping'), 'M12 21v-6M12 15c-4 0-6-2.5-6-5.5S9 4 12 3c3 1 6 3.5 6 6.5S16 15 12 15zM12 15l3-4M12 12l-2.5-3'),
  (('piscina', 'jacuzzi', 'lago', 'río', 'quebrada', 'pozo'), 'M3 16c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5M3 20c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5M8 13V6a2 2 0 0 1 4 0M12 13V6a2 2 0 0 1 4 0'),
  (('gimnasio', 'deportiv', 'cancha', 'baloncesto', 'futbol', 'fútbol'), 'M6 8v8M3 10v4M18 8v8M21 10v4M6 12h12'),
  (('ascensor',), 'M5 3h14v18H5zM9 8l2-2 2 2M9 15l2 2 2-2M11 6v11'),
  (('garaje', 'parqueadero', 'bahias', 'bahías', 'cochera'), 'M5 16v3M19 16v3M3 16h18v-5l-2-5a2 2 0 0 0-1.8-1H6.8A2 2 0 0 0 5 6l-2 5zM7 13h.01M17 13h.01M3 11h18'),
  (('vigilancia', 'portería', 'porteria', 'circuito cerrado', 'seguridad', 'tarjetas', 'detección de humo', 'alarma'), 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM9 12l2 2 4-4'),
  (('mascotas',), 'M8 7a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM16 7a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM4 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM20 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM12 11c3 0 6 3 6 6a3 3 0 0 1-3 3c-1.5 0-2-1-3-1s-1.5 1-3 1a3 3 0 0 1-3-3c0-3 3-6 6-6z'),
  (('agua', 'tanques'), 'M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11zM9 15a3 3 0 0 0 3 3'),
  (('electricidad', 'internet'), 'M13 2L5 13h6l-1 9 8-12h-6z'),
  (('gas', 'calentador', 'chimenea', 'barbacoa', 'parrilla', 'quincho'), 'M12 21c-4 0-6-3-6-6 0-3 2-5 3-7 0 2 1 3 2 3 0-4 2-6 4-8 0 3 3 5 3 9 0 4-2 9-6 9zM12 21c-2 0-3-1.5-3-3s1-3 3-5c2 2 3 3 3 5s-1 3-3 3z'),
  (('clósets', 'closets', 'armarios', 'vestidor', 'depósito', 'deposito', 'altillo'), 'M4 3h16v18H4zM12 3v18M9.5 12h.01M14.5 12h.01'),
  (('lavandería', 'lavanderia'), 'M5 3h14v18H5zM12 14a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM8 6h.01M11 6h2'),
  (('vista', 'montaña', 'montana', 'luz en la mañana', 'turístic', 'turistic'), 'M3 20l6-9 4 6 2-3 6 6zM17 4a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z'),
  (('baño', 'bano', 'sauna', 'turco'), 'M4 13h16v2a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM6 13V6a2 2 0 0 1 4 0M8 8h4M8 20l-1 2M16 20l1 2'),
  (('infantil',), 'M12 7a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM12 7v6M8 10h8M12 13l-3 8M12 13l3 8'),
  (('salón', 'salon', 'área social', 'area social', 'kiosko', 'kiosco'), 'M8 10a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM16 10a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM2 20v-1a5 5 0 0 1 5-5h2a5 5 0 0 1 5 5v1M14 14h2a5 5 0 0 1 5 5v1'),
  (('transporte', 'trans.', 'público', 'publico', 'zona urbana'), 'M5 4h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zM3 11h18M7 17v3M17 17v3M7 14h.01M17 14h.01'),
  (('colegio', 'universidad', 'jardines', 'biblioteca', 'estudio'), 'M3 6c3-1.5 6-1.5 9 0 3-1.5 6-1.5 9 0v13c-3-1.5-6-1.5-9 0-3-1.5-6-1.5-9 0zM12 6v13'),
  (('comercial', 'tiendas', 'restaurante'), 'M5 8h14l1 12H4zM9 8V6a3 3 0 0 1 6 0v2'),
  (('parques', 'parque'), 'M12 21v-7M12 14c-3 0-5-2-5-5a5 5 0 0 1 10 0c0 3-2 5-5 5zM8 21h8'),
  (('acceso pavimentado', 'ubicación', 'ubicacion', 'adosado', 'residencial', 'urbanización', 'urbanizacion', 'unifamiliar', 'multifamiliar'), 'M3 21h18M5 21V9l7-6 7 6v12M10 21v-6h4v6'),
  (('basura',), 'M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14M10 11v6M14 11v6'),
  (('aire', 'doble ventana', 'ventana'), 'M3 4h18v16H3zM12 4v16M3 12h18'),
  (('citófono', 'citofono', 'intercomunicador'), 'M6 3h12v18H6zM9 7h6M9 11h6M12 16h.01'),
  (('discapacitados',), 'M12 6a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM10 8h4l1 5h4l-2 7M9 11a5 5 0 1 0 6 6'),
  (('alquilado', 'arrendado'), 'M4 5h16v16H4zM4 10h16M8 3v4M16 3v4M9 15l2 2 4-4'),
  (('lujo', 'reformado', 'moderno', 'amoblado', 'suelo', 'cerámica', 'ceramica', 'mármol', 'marmol'), 'M12 3l2.5 5.5L20 9l-4 4 1 6-5-3-5 3 1-6-4-4 5.5-.5z'),
  (('habitación', 'habitacion', 'hall', 'alcoba'), 'M3 18v-6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v6M3 18h18M5 10V6h14v4M8 10V8h3v2M13 10V8h3v2'),
]
ICONO_DEF = 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM8.5 12.5l2.5 2.5 4.5-5'
def icono(texto):
    t = texto.lower()
    for claves, d in ICONOS:
        if any(k in t for k in claves):
            return d
    return ICONO_DEF
def li_icono(x):
    return f'<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{icono(x)}"/></svg><span>{e(x)}</span></li>'

# ---------- tarjetas ----------
def card(i, r):
    c = COVER[r['code']]
    first = i % 7 in (0, 6)
    sizes = '(max-width: 767px) 100vw, (max-width: 1023px) 50vw, 33vw'
    alts = []
    for k in range(r['fotos']):
        if k == c: continue
        anch = '900' if FOTOS[r['code'] + '_' + str(k)][0] > 480 else '480'
        alts.append(BASE + 'assets/img/inmuebles/' + r['code'] + '_' + str(k) + '_' + anch + '.webp')
    alts = alts[:2]
    return (f'<a class="card" href="{BASE}{r["page"]}" data-code="{r["code"]}" data-zona="{e(zona_de(r))}" data-tipo="{r["tipo"]}" data-precio="{r["precio"]}" data-alts="{"|".join(alts)}" data-d="{i % 3}">'
            f'<div class="card-media">{img(r["code"], c, sizes=sizes, alt=(r["nombre"] + ", " + r["ciudad"]))}<span class="card-tipo">{TIPO[r["tipo"]]}</span><span class="card-precio num">{cop(r["precio"])}</span></div>'
            f'<div class="card-cap"><span class="nombre">{e(r["nombre"])}</span><span class="meta"><span class="ciudad">{e(r["ciudad"])}</span><span class="datos">{datos_cortos(r)}</span></span></div></a>')
orden = sorted(L, key=lambda r: -r['precio'])
cards = ''.join(card(i, r) for i, r in enumerate(orden))

# ---------- cinta ----------
cinta_items = ''.join(f'<a href="{r["page"]}" tabindex="-1"><span class="c">{e(r["ciudad"])}</span><span>{e(r["nombre"])}</span><span class="p num">{cop(r["precio"])}</span></a>' for r in L)

# ---------- fincas ----------
FINCAS = [('8278105', 1, '11.100', 'm²', 'Finca en la vereda Popalito, Barbosa', 'Terreno 90 % explanado con lago, quebrada, kiosko y casa de mayordomo; 332 m² construidos en seis alcobas.'),
          ('10305123', 0, '3.500', 'm²', 'Finca en la vereda Juan Cojo, Girardota', 'Árboles frutales, kiosko y vista a la montaña, sector Comfamita. Diez puestos de garaje.'),
          ('8045865', 1, '1.000', 'm²', 'Finca en la vereda San Esteban, Girardota', 'Jardín y frutales cerca de la zona urbana y del transporte público. Dos garajes.'),
          ('9792189', 0, '294', 'm²', 'Casa lote en La Azulita, Copacabana', 'Lote de 117 m² con 294 m² construidos en seis habitaciones; permite construir cinco pisos.')]
fincas = ''.join(f'<a class="finca" href="{by[c]["page"]}"><div class="finca-media reveal">{img(c, i, sizes="(max-width: 1023px) 100vw, 58vw", alt=nombre)}</div>'
                 f'<div class="finca-text"><span class="area num rise" data-count="{area}">{area}<small>{unit}</small></span><span class="nombre">{e(nombre)}</span><span class="precio num">{cop(by[c]["precio"])}</span><p class="nota">{e(nota)}</p></div></a>'
                 for c, i, area, unit, nombre, nota in FINCAS)

# ---------- preguntas ----------
FAQ = [('¿Cómo agendo una visita?', 'Escríbenos por WhatsApp con el nombre o el código del inmueble. Un asesor coordina contigo el día y la hora y te acompaña en la visita.'),
       ('¿Qué significa el estrato?', 'Es la clasificación de 1 a 6 que las ciudades colombianas dan a cada vivienda según su entorno, y define las tarifas de los servicios públicos. Las fincas figuran como rurales.'),
       ('¿Qué incluye la cuota de administración?', 'Los gastos comunes de la unidad: portería, aseo, ascensores, piscina o gimnasio si los hay. Se paga cada mes. Los edificios sin zonas comunes no la cobran, como el apartamento de Cuarta Brigada.'),
       ('¿Puedo comprar con crédito hipotecario?', 'Sí. El banco o el leasing financia una parte del precio según su propia política y pide un avalúo del inmueble. El asesor te orienta sobre los documentos que suelen pedir.'),
       ('¿Los precios son negociables?', 'El precio publicado es el que pide el propietario. Cualquier oferta se presenta por escrito a través del asesor, que la lleva al propietario.'),
       ('¿Solo venden en Medellín?', 'No. Hoy hay inmuebles en Bello, Copacabana, Girardota, Barbosa, Itagüí, Envigado, Sabaneta y La Estrella, y la empresa publica cerca de 400 inmuebles en Antioquia.')]
faq = '\n'.join(f'<details class="pregunta"><summary>{e(q)}<svg viewBox="0 0 22 22" aria-hidden="true"><path d="M11 3v16M3 11h16"/></svg></summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ))

# ---------- JSON-LD ----------
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "RealEstateAgent", "@id": SITE + "#agencia", "name": "Habitar Propiedad Raíz", "url": SITE, "telephone": "+573003852496", "email": MAIL,
     "address": {"@type": "PostalAddress", "addressLocality": "Medellín", "addressRegion": "Antioquia", "addressCountry": "CO"},
     "areaServed": ["Medellín", "Envigado", "Sabaneta", "Itagüí", "La Estrella", "Bello", "Copacabana", "Girardota", "Barbosa"], "sameAs": [IG]},
    {"@type": "ItemList", "name": "Inmuebles en venta", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Offer", "name": r['nombre'], "url": SITE + r['page'], "price": r['precio'], "priceCurrency": "COP",
         "itemOffered": {"@type": "Residence", "name": r['nombre'], "address": {"@type": "PostalAddress", "addressLocality": r['ciudad'], "addressRegion": "Antioquia", "addressCountry": "CO"},
                         "floorSize": {"@type": "QuantitativeValue", "value": r['area'], "unitCode": "MTK"}, "numberOfRooms": r['alcobas']}}} for i, r in enumerate(L)]}]}

# datos para JS (panel, mapa, cinta)
def fotos_js(r):
    out = []
    for i in range(r['fotos']):
        w, h = FOTOS[f'{r["code"]}_{i}']
        out.append(f'assets/img/inmuebles/{r["code"]}_{i}_{"900" if w > 480 else "480"}.webp')
    return out
mapdata = [dict(code=r['code'], nombre=r['nombre'], ciudad=r['ciudad'], barrio=r['barrio'], tipo=TIPO[r['tipo']], zona=zona_de(r), lat=r['lat'], lng=r['lng'], aprox=r['aprox'],
                precio=cop(r['precio']), datos=datos_cortos(r), cotas=cotas_grid(r), nota=f'{TIPO[r["tipo"]]} en {r["barrio"]}, {r["ciudad"]}. {r["nota"]}', wa=wa_inm(r), page=r['page'], fotos=fotos_js(r)) for r in L]

import os as _os
def video_de(code):
    """Devuelve las rutas del recorrido en video si existe assets/video/<código>.mp4."""
    base = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'assets', 'video')
    if _os.path.exists(_os.path.join(base, f'{code}.mp4')):
        return {'mp4': f'assets/video/{code}.mp4', 'loop': f'assets/video/{code}-loop.mp4', 'poster': f'assets/video/{code}.jpg',
                'has_loop': _os.path.exists(_os.path.join(base, f'{code}-loop.mp4'))}
    return None
hero = by['10315278']
hero_tag = by['10315278']
n_muni = len({r['ciudad'] for r in L})
total_min = min(r['precio'] for r in L)
h1_words = ['Habitar', 'el', 'Valle', 'de', 'Aburrá']
h1 = ''.join(f'<span class="w-wrap{" w-foto" if i == 0 else ""}"><span class="w">{w}</span></span>{"<br>" if i == 0 else " "}' for i, w in enumerate(h1_words)).strip()

page = f'''<!DOCTYPE html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Inmobiliaria en Medellín | Habitar Propiedad Raíz</title>
<meta name="description" content="Apartamentos, casas y fincas en venta en Medellín, Envigado, Sabaneta, Bello, Itagüí y municipios de Antioquia. 20 inmuebles con precio, área, estrato y administración. Escríbenos por WhatsApp.">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="Habitar el Valle de Aburrá | Habitar Propiedad Raíz">
<meta property="og:description" content="Inmobiliaria en Medellín. 20 apartamentos, casas y fincas en venta de Barbosa a La Estrella, con precio, área y estrato.">
<meta property="og:image" content="{SITE}assets/img/inmuebles/10315278_5_900.webp">
<meta property="og:locale" content="es_CO">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/BricolageGrotesque-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/fonts/fonts.css">
<link rel="stylesheet" href="assets/css/site.css">
<link rel="preload" href="assets/img/inmuebles/10315278_5_900.webp" as="image" fetchpriority="high">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>document.documentElement.classList.add('js')</script>
{CONV_JS}
</head>
<body>
<a class="skip" href="#inmuebles">Ir a los inmuebles</a>

<nav class="nav" aria-label="Principal">
  <a class="brand" href="#">Habitar<span>Propiedad Raíz</span></a>
  <div class="links" id="links">
    <a href="#inmuebles">Inmuebles</a><a href="#plano">Mapa</a><a href="#fincas">Fincas</a><a href="#vender">Vender</a><a href="#preguntas">Preguntas</a><a href="#contacto">Contacto</a>
  </div>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="links">Menú</button>
  <a class="btn cta-nav" href="{WA_GEN}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a>
</nav>

<header class="hero">
  <div class="hero-top wrap">
    <h1>{h1}</h1>
    <div class="hero-side">
      <p class="t-lead"><strong>Inmobiliaria en Medellín.</strong> Apartamentos, casas y fincas en venta de Barbosa a La Estrella, desde {cop(total_min)}.</p>
      <a class="btn" href="{WA_GEN}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a>
    </div>
  </div>
  <div class="hero-photo{' has-video' if video_de(hero['code']) else ''}" id="hero-photo">
    {(f'<video id="hero-video" class="hero-video" muted loop playsinline preload="none" poster="{video_de(hero["code"])["poster"]}" data-src="{video_de(hero["code"])["loop"]}" aria-label="Recorrido en video del dúplex en Aves María, Sabaneta"></video>') if video_de(hero['code']) else ''}
    {img(hero['code'], 5, sizes='100vw', alt='Balcón del dúplex en Aves María, Sabaneta, con vista al Valle de Aburrá', loading='', prio='high')}
    <a class="hero-tag" href="{hero_tag['page']}">
      <span class="precio num">{cop(hero_tag['precio'])}</span><span class="nombre">{e(hero_tag['nombre'])}</span><span class="meta">{e(hero_tag['ciudad'])} · {datos_cortos(hero_tag)}</span><span class="ver">Ver inmueble<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4"/></svg></span>
    </a>
  </div>
  <div class="hero-facts">
    <div class="rise"><span class="n num" data-count="{len(L)}">{len(L)}</span><span class="l">inmuebles en venta</span></div>
    <div class="rise" data-d="1"><span class="n num" data-count="{n_muni}">{n_muni}</span><span class="l">municipios del Valle de Aburrá</span></div>
    <div class="rise" data-d="2"><span class="n num">{cop(total_min)[:4]} mill.</span><span class="l">el más económico, en Bello</span></div>
    <div class="rise" data-d="3"><span class="n num" data-count="11100">11.100</span><span class="l">m² de tierra en Barbosa</span></div>
  </div>
  <div class="cinta" aria-hidden="true"><div class="cinta-track">{cinta_items}{cinta_items}</div></div>
</header>

<main>
<section class="catalogo wrap" id="inmuebles" aria-labelledby="h-inm">
  <div class="catalogo-head">
    <h2 id="h-inm" class="t-h2 rise">Veinte inmuebles en venta</h2>
    <p class="t-lead">Con precio, área, alcobas, estrato y administración. Toca uno para ver sus fotos y escribirnos.</p>
  </div>
  <div class="filtros" role="group" aria-label="Filtrar inmuebles">
    <button type="button" data-f="zona" data-v="" aria-pressed="true">Todos</button>
    <button type="button" data-f="zona" data-v="Norte del valle" aria-pressed="false">Norte</button>
    <button type="button" data-f="zona" data-v="Medellín" aria-pressed="false">Medellín</button>
    <button type="button" data-f="zona" data-v="Sur del valle" aria-pressed="false">Sur</button>
    <span class="sep" aria-hidden="true"></span>
    <button type="button" data-f="tipo" data-v="apartamento" aria-pressed="false">Apartamentos</button>
    <button type="button" data-f="tipo" data-v="casa" aria-pressed="false">Casas</button>
    <button type="button" data-f="tipo" data-v="finca" aria-pressed="false">Fincas</button>
    <span class="conteo" id="conteo">20 inmuebles</span>
  </div>
  <div class="presupuesto">
    <label for="rango">¿Hasta cuánto quieres invertir?</label>
    <output for="rango" id="rango-out" class="num">Hasta $1.600 millones</output>
    <input type="range" id="rango" min="285" max="1600" step="5" value="1600" aria-label="Presupuesto máximo en millones de pesos">
    <div class="escala"><span>$285 millones</span><span>$1.600 millones</span></div>
  </div>
  <div class="cards" id="cards">
    {cards}
    <p class="cards-empty">No hay inmuebles con ese filtro. Prueba otra zona, otro tipo o sube el presupuesto.</p>
  </div>
</section>

<section class="mapa wrap" id="plano" aria-labelledby="h-plano">
  <div class="grid">
    <div class="mapa-aside">
      <h2 id="h-plano" class="rise">El plano del valle</h2>
      <p class="mapa-note">Veinte inmuebles entre Barbosa y La Estrella. Toca un punto para ver su ficha.</p>
      <div class="filtros" role="group" aria-label="Filtrar el plano por zona">
        <button type="button" data-mz="" aria-pressed="true">Todos</button>
        <button type="button" data-mz="Norte del valle" aria-pressed="false">Norte</button>
        <button type="button" data-mz="Medellín" aria-pressed="false">Medellín</button>
        <button type="button" data-mz="Sur del valle" aria-pressed="false">Sur</button>
        <button type="button" data-mz="finca" aria-pressed="false">Fincas</button>
      </div>
      <aside class="mapa-ficha" id="mapa-ficha" aria-live="polite"><p class="mapa-ficha-empty">Toca un punto del plano para ver el inmueble.</p></aside>
      <p class="mapa-note">Cinco puntos (Bello y las fincas de Girardota) están ubicados por barrio o vereda, no por dirección exacta.</p>
    </div>
    <div class="mapa-stage">
      <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="cianotipo" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0.886 0 0 0 0.114  0 0.753 0 0 0.247  0 0 0.451 0 0.549  0 0 0 1 0"/></filter></svg>
      <div id="map" role="region" aria-label="Plano con los 20 inmuebles en venta"></div>
      <p class="map-fallback" id="map-fallback">El plano se carga con JavaScript. Arriba está la lista completa de los inmuebles.</p>
    </div>
  </div>
</section>

<section class="fincas wrap" id="fincas" aria-labelledby="h-fincas">
  <div class="fincas-head">
    <h2 id="h-fincas" class="t-h2 rise">Fincas y casas con tierra</h2>
    <p class="t-lead">Girardota, Barbosa y Copacabana: la tierra se mide en metros cuadrados, no en alcobas.</p>
  </div>
  <div class="fincas-list">{fincas}</div>
</section>

<section class="vender wrap" id="vender" aria-labelledby="h-vender">
  <h2 id="h-vender" class="rise">¿Vendes o permutas tu inmueble?</h2>
  <div class="vender-row">
    <p class="t-lead">Cuéntanos cuál es y dónde queda. Trabajamos en Medellín y en todo el Valle de Aburrá, con acompañamiento del asesor desde la primera visita hasta la escritura.</p>
    <a class="btn btn-dark" href="{WA_VENDER}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a>
  </div>
</section>

<section class="preguntas wrap" id="preguntas" aria-labelledby="h-faq">
  <div class="grid">
    <h2 id="h-faq" class="t-h2 rise">Preguntas que nos hacen</h2>
    <div class="preguntas-list">{faq}</div>
  </div>
</section>
</main>

<footer class="pie wrap" id="contacto">
  <div class="pie-top">
    <h2 class="rise">Escríbenos por un inmueble o para vender el tuyo.</h2>
    <div class="canales">
      <a class="btn" href="{WA_GEN}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a>
      <a href="tel:+573003852496" class="num">{TEL}</a>
      <a href="mailto:{MAIL}">{MAIL}</a>
      <a href="{IG}" target="_blank" rel="noopener">Instagram @habitar_propiedadr</a>
      <p class="ciudad">Medellín, Antioquia</p>
    </div>
  </div>
  <svg class="wordmark" viewBox="0 0 1000 205" aria-hidden="true" focusable="false"><text x="-4" y="195" textLength="1008" lengthAdjust="spacingAndGlyphs" font-size="250">Habitar</text></svg>
  <div class="grid pie-row">
    <div class="pie-links">
      <div><p>Secciones</p><ul><li><a href="#inmuebles">Inmuebles</a></li><li><a href="#plano">Mapa</a></li><li><a href="#fincas">Fincas</a></li><li><a href="#vender">Vender</a></li><li><a href="#preguntas">Preguntas</a></li></ul></div>
      <div><p>Municipios</p><ul>{''.join(f'<li><a href="#plano" data-muni="{c}">{c}</a></li>' for c in ['Medellín','Envigado','Sabaneta','Itagüí','La Estrella','Bello','Copacabana','Girardota','Barbosa'])}</ul></div>
      <div><p>Redes</p><ul><li><a href="{IG}" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/habitarpropiedadraiz/" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://www.youtube.com/channel/UCQ5WNC4dUs8jG9SJyaEYlJQ" target="_blank" rel="noopener">YouTube</a></li></ul></div>
    </div>
  </div>
  <div class="pie-legal">
    <p>© 2026 Habitar Propiedad Raíz · Fotos de los inmuebles: Habitar Propiedad Raíz · Mapa: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> · <a href="{SITE}main-contenido-cat-6.htm" target="_blank" rel="noopener">Políticas de privacidad</a></p>
    <a href="#">Volver arriba</a>
  </div>
</footer>

<div class="cursor" id="cursor" aria-hidden="true"><span>Ver</span></div>
<div class="wa-bar" id="wa-bar"><span>Habitar</span><a class="btn" href="{WA_GEN}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a></div>

<script>window.INMUEBLES = {json.dumps(mapdata, ensure_ascii=False)};</script>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''
page = _sin_wa_directo(_sin_wa_directo(page, WA_GEN), WA_VENDER)
(ROOT / 'index.html').write_text(page, encoding='utf-8')
print('index.html', len(page), 'bytes')

# ---------- páginas de detalle ----------
def nav_html(base):
    return f'''<nav class="nav" aria-label="Principal">
  <a class="brand" href="{base}index.html">Habitar<span>Propiedad Raíz</span></a>
  <div class="links" id="links">
    <a href="{base}index.html#inmuebles">Inmuebles</a><a href="{base}index.html#plano">Mapa</a><a href="{base}index.html#fincas">Fincas</a><a href="{base}index.html#vender">Vender</a><a href="{base}index.html#preguntas">Preguntas</a><a href="{base}index.html#contacto">Contacto</a>
  </div>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="links">Menú</button>
  <a class="btn cta-nav" href="{WA_GEN}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a>
</nav>'''

def footer_html(base, wa=None):
    wa = wa or WA_GEN
    return f'''<footer class="pie wrap" id="contacto">
  <div class="pie-top">
    <h2 class="rise">Escríbenos por un inmueble o para vender el tuyo.</h2>
    <div class="canales">
      <a class="btn" href="{wa}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a>
      <a href="tel:+573003852496" class="num">{TEL}</a>
      <a href="mailto:{MAIL}">{MAIL}</a>
      <a href="{IG}" target="_blank" rel="noopener">Instagram @habitar_propiedadr</a>
      <p class="ciudad">Medellín, Antioquia</p>
    </div>
  </div>
  <svg class="wordmark" viewBox="0 0 1000 205" aria-hidden="true" focusable="false"><text x="-4" y="195" textLength="1008" lengthAdjust="spacingAndGlyphs" font-size="250">Habitar</text></svg>
  <div class="grid pie-row">
    <div class="pie-links">
      <div><p>Secciones</p><ul><li><a href="{base}index.html#inmuebles">Inmuebles</a></li><li><a href="{base}index.html#plano">Mapa</a></li><li><a href="{base}index.html#fincas">Fincas</a></li><li><a href="{base}index.html#vender">Vender</a></li><li><a href="{base}index.html#preguntas">Preguntas</a></li></ul></div>
      <div><p>Municipios</p><ul>{''.join(f'<li><a href="{base}index.html#plano" data-muni="{c}">{c}</a></li>' for c in ['Medellín','Envigado','Sabaneta','Itagüí','La Estrella','Bello','Copacabana','Girardota','Barbosa'])}</ul></div>
      <div><p>Redes</p><ul><li><a href="{IG}" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/habitarpropiedadraiz/" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://www.youtube.com/channel/UCQ5WNC4dUs8jG9SJyaEYlJQ" target="_blank" rel="noopener">YouTube</a></li></ul></div>
    </div>
  </div>
  <div class="pie-legal">
    <p>© 2026 Habitar Propiedad Raíz · Fotos de los inmuebles: Habitar Propiedad Raíz · Mapa: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> · <a href="{SITE}main-contenido-cat-6.htm" target="_blank" rel="noopener">Políticas de privacidad</a></p>
    <a href="#">Volver arriba</a>
  </div>
</footer>'''

def detail_page(r):
    global BASE
    BASE = '../'
    tipo = TIPO[r['tipo']]
    cover = COVER[r['code']]
    otros = [x for x in sorted(L, key=lambda x: abs(x['precio'] - r['precio'])) if x['code'] != r['code'] and (x['ciudad'] == r['ciudad'] or zona_de(x) == zona_de(r))][:3]
    if len(otros) < 3:
        otros += [x for x in sorted(L, key=lambda x: abs(x['precio'] - r['precio'])) if x['code'] != r['code'] and x not in otros][:3 - len(otros)]
    # galería en carrusel: una foto a la vez, completa (sin recorte), pasa sola y se abre en grande al tocarla
    orden_fotos = [cover] + [i for i in range(r['fotos']) if i != cover]
    total = len(orden_fotos)
    slides, minis = '', ''
    for pos, i in enumerate(orden_fotos):
        w, h = FOTOS[r['code'] + '_' + str(i)]
        grande = BASE + 'assets/img/inmuebles/' + r['code'] + '_' + str(i) + '_' + ('1600' if w >= 1600 else '900' if w > 480 else '480') + '.webp'
        # tamaño real del archivo servido: la foto nunca se muestra más grande que sus píxeles
        nw = min(w, 1600 if w >= 1600 else 900) if w > 480 else min(w, 480); nh = round(h * nw / w)
        alt_txt = r['nombre'] + ', ' + r['ciudad'] if pos == 0 else 'Foto ' + str(pos + 1) + ' de ' + r['nombre'] + ', ' + r['ciudad']
        pic = img(r['code'], i, sizes='(max-width: 767px) 100vw, 90vw', alt=alt_txt, loading='', prio=('high' if pos == 0 else ''))
        fondo = BASE + 'assets/img/inmuebles/' + r['code'] + '_' + str(i) + '_480.webp'
        slides += ('<figure class="slide" role="group" aria-roledescription="foto" aria-label="' + str(pos + 1) + ' de ' + str(total) + '" style="--nw:' + str(nw) + 'px;--nh:' + str(nh) + 'px">'
                   '<img class="slide-fondo" src="' + fondo + '" alt="" aria-hidden="true" loading="lazy" decoding="async">'
                   '<a href="' + grande + '" class="foto-link" data-n="' + str(pos) + '" aria-label="Ver la foto ' + str(pos + 1) + ' de ' + str(total) + ' en grande">' + pic + '</a></figure>')
        minis += ('<button type="button" data-ir="' + str(pos) + '"' + (' aria-current="true"' if pos == 0 else '') + ' aria-label="Ir a la foto ' + str(pos + 1) + '">'
                  + img(r['code'], i, sizes='96px', alt='', loading='lazy') + '</button>')
    fotos = ('<div class="carrusel" id="carrusel" aria-roledescription="carrusel" aria-label="Fotos del inmueble">'
             '<div class="car-pista" id="car-pista" tabindex="0">' + slides + '</div>'
             '<button class="car-btn car-ant" type="button" data-car="ant" aria-label="Foto anterior"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
             '<button class="car-btn car-sig" type="button" data-car="sig" aria-label="Foto siguiente"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>'
             '<p class="car-contador" aria-live="polite"><span id="car-n">1</span> / ' + str(total) + '</p>'
             '<button class="car-pausa" type="button" data-car="pausa" aria-pressed="false" aria-label="Pausar el paso automático"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="ic-pausa" d="M8 5v14M16 5v14"/><path class="ic-play" d="M7 4l13 8-13 8z"/></svg></button>'
             '</div>'
             '<div class="car-minis" id="car-minis" aria-label="Miniaturas">' + minis + '</div>')
    est = 'Rural' if r['estrato'] == 'Rural' else str(r['estrato'])
    datos = [(m2(r['area']) + (' de tierra' if r['tipo'] == 'finca' else ''), 'Área'), (str(r['alcobas']), 'Alcobas'), (str(r['banos']), 'Baños'),
             (str(r['garajes']) if r['garajes'] else 'No', 'Garajes'), (est, 'Estrato')]
    if r['piso'] and r['tipo'] == 'apartamento': datos.append((str(r['piso']), 'Piso'))
    if r['admin'] == 0: datos.append(('No paga', 'Administración'))
    elif r['admin']: datos.append((cop(r['admin']), 'Admin. al mes'))
    datos.append((r['code'], 'Código'))
    datos_html = ''.join(f'<div class="dato"><span class="v num">{e(v)}</span><span class="k">{e(k)}</span></div>' for v, k in datos)
    JUNK = ('street view', 'ver ubicación', 'ver ubicacion', 'contacte al agente', 'descripción adicional', 'creado con la tecnología de',
            'habitar propiedad raiz', 'wasi.co', 'tour 360º', 'tour 360', 'ubicación exterior', '×', '...', '-->', 'inmueble de lujo')
    def limpia(xs):
        out = []
        for x in xs:
            x = ' '.join(x.split())
            xl = x.lower()
            if (not x or '<' in x or '$' in x or '+57' in x or len(x) > 48 or xl in JUNK or xl.startswith('pedido') or xl.startswith('se recibe')
                    or xl in {o.lower() for o in out}):
                continue
            if xl.startswith('esta alquilado'): x = 'Está' + x[4:]
            out.append(x)
        return out
    ext = limpia(r.get('externas', []))
    ext_l = {x.lower() for x in ext}
    inn = [x for x in limpia(r.get('internas', [])) if x.lower() not in ext_l]
    internas = ''.join(li_icono(x) for x in inn)
    externas = ''.join(li_icono(x) for x in ext)
    otros_html = ''.join(card(i, x) for i, x in enumerate(otros))
    vid = video_de(r['code'])
    video_html = ''
    if vid:
        video_html = f'''
<section class="det-video wrap" id="video" aria-labelledby="h-video">
  <div class="det-video-head">
    <h2 id="h-video" class="t-h2 rise">Recórrelo en video</h2>
    <p class="t-lead">Medio minuto por la sala, la escalera, el segundo piso y el balcón con la vista al valle.</p>
  </div>
  <div class="det-video-marco reveal">
    <video controls preload="metadata" playsinline poster="{BASE}{vid['poster']}" aria-label="Recorrido en video de {e(r['nombre'])}, {e(r['ciudad'])}">
      <source src="{BASE}{vid['mp4']}" type="video/mp4">
      Tu navegador no reproduce video; <a href="{BASE}{vid['mp4']}">descarga el recorrido</a>.
    </video>
  </div>
</section>'''
    ld = {"@context": "https://schema.org", "@type": "Offer", "name": r['nombre'], "url": SITE + r['page'], "price": r['precio'], "priceCurrency": "COP",
          "image": [SITE + f'assets/img/inmuebles/{r["code"]}_{cover}_900.webp'],
          "seller": {"@type": "RealEstateAgent", "name": "Habitar Propiedad Raíz", "telephone": "+573003852496", "url": SITE},
          "itemOffered": {"@type": {"apartamento": "Apartment", "casa": "House", "finca": "House"}[r['tipo']], "name": r['nombre'],
                          "address": {"@type": "PostalAddress", "addressLocality": r['ciudad'], "addressRegion": "Antioquia", "addressCountry": "CO"},
                          "floorSize": {"@type": "QuantitativeValue", "value": r['area'], "unitCode": "MTK"}, "numberOfRooms": r['alcobas'], "numberOfBathroomsTotal": r['banos'],
                          "geo": {"@type": "GeoCoordinates", "latitude": r['lat'], "longitude": r['lng']}}}
    if vid:
        ld["itemOffered"]["video"] = {"@type": "VideoObject", "name": f"Recorrido en video: {r['nombre']}, {r['ciudad']}",
            "description": f"Recorrido por {r['nombre']} en {r['ciudad']}: {r['nota']}", "thumbnailUrl": SITE + vid['poster'],
            "contentUrl": SITE + vid['mp4'], "uploadDate": "2026-12-08", "duration": "PT25S"}
    title = f'{r["nombre"]}, {r["ciudad"]} · {cop(r["precio"])} | Habitar Propiedad Raíz'
    desc = f'{tipo} en venta en {r["barrio"]}, {r["ciudad"]}: {m2(r["area"]).replace(chr(160), " ")}, {r["alcobas"]} alcobas, {r["banos"]} baños, {est.lower()}. {cop(r["precio"])}. {r["nota"]}'[:300]
    aprox = '<p class="aprox">En el mapa está ubicado por barrio o vereda, no por dirección exacta.</p>' if r['aprox'] else ''
    one = dict(code=r['code'], nombre=r['nombre'], ciudad=r['ciudad'], lat=r['lat'], lng=r['lng'], aprox=r['aprox'], precio=cop(r['precio']))
    page = f'''<!DOCTYPE html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{r['page']}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(r['nombre'])}, {e(r['ciudad'])} · {cop(r['precio'])}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}assets/img/inmuebles/{r['code']}_{cover}_900.webp">
<meta property="og:locale" content="es_CO">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="preload" href="../assets/fonts/BricolageGrotesque-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/fonts/fonts.css">
<link rel="stylesheet" href="../assets/css/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>document.documentElement.classList.add('js')</script>
{CONV_JS}
</head>
<body class="detalle">
<a class="skip" href="#datos">Ir a los datos</a>
{nav_html('../')}

<main>
<header class="det-head wrap">
  <p class="miga"><a href="../index.html#inmuebles">Inmuebles</a> <span>/</span> <a href="../index.html#plano" data-muni="{e(r['ciudad'])}">{e(r['ciudad'])}</a> <span>/</span> {tipo}</p>
  <div class="det-top">
    <h1>{e(r['nombre'])}</h1>
    <div class="det-side">
      <p class="det-precio num">{cop(r['precio'])}</p>
      <p class="det-meta">{tipo} en {e(r['barrio'])}, {e(r['ciudad'])} · {datos_cortos(r)}</p>
      <a class="btn" href="{wa_inm(r)}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a>
    </div>
  </div>
</header>

<section class="det-galeria wrap" aria-label="Fotos">
  <div class="fotos">{fotos}</div>
  <dialog class="visor" id="visor" aria-label="Fotos de {e(r['nombre'])}">
    <button class="visor-cerrar" type="button" data-visor="cerrar" aria-label="Cerrar">×</button>
    <button class="visor-ant" type="button" data-visor="ant" aria-label="Foto anterior"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
    <figure class="visor-marco"><img id="visor-img" alt=""><figcaption id="visor-pie"></figcaption></figure>
    <button class="visor-sig" type="button" data-visor="sig" aria-label="Foto siguiente"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
  </dialog>
</section>
{video_html}
<section class="det-datos wrap" id="datos" aria-labelledby="h-datos">
  <div class="grid">
    <h2 id="h-datos" class="t-h2 rise">Los datos</h2>
    <div class="det-fichas">{datos_html}</div>
    <p class="det-nota t-lead">{e(r['nota'])}</p>
  </div>
</section>

<section class="det-carac wrap" aria-labelledby="h-carac">
  <div class="grid">
    <h2 id="h-carac" class="t-h2 rise">Lo que tiene</h2>
    <div class="carac-cols">
      <div><h3>Por dentro</h3><ul>{internas or '<li>Sin detalle publicado</li>'}</ul></div>
      <div><h3>La unidad y el sector</h3><ul>{externas or '<li>Sin detalle publicado</li>'}</ul></div>
    </div>
  </div>
</section>

<section class="det-mapa mapa wrap" id="plano" aria-labelledby="h-ubi">
  <div class="grid">
    <div class="mapa-aside">
      <h2 id="h-ubi" class="rise">Dónde queda</h2>
      <p class="mapa-note">{e(r['barrio'])}, {e(r['ciudad'])}. {aprox and 'Ubicado por barrio o vereda, no por dirección exacta.' or 'Toca el punto para ampliar.'}</p>
      <a class="link" href="../index.html#plano">Ver los veinte en el plano</a>
    </div>
    <div class="mapa-stage">
      <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="cianotipo" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0.886 0 0 0 0.114  0 0.753 0 0 0.247  0 0 0.451 0 0.549  0 0 0 1 0"/></filter></svg>
      <div id="map" role="region" aria-label="Mapa con la ubicación del inmueble"></div>
      <p class="map-fallback" id="map-fallback">El mapa se carga con JavaScript.</p>
    </div>
  </div>
</section>

<section class="det-otros wrap" aria-labelledby="h-otros">
  <h2 id="h-otros" class="t-h2 rise">Otros en la zona</h2>
  <div class="cards cards-3" id="cards">{otros_html}</div>
</section>
</main>

{footer_html('../', wa_inm(r))}
<div class="wa-bar" id="wa-bar"><span class="num">{cop(r['precio'])}</span><a class="btn" href="{wa_inm(r)}" target="_blank" rel="noopener">{ICON_WA}Escribir por WhatsApp</a></div>
<script>window.INMUEBLES = {json.dumps([one], ensure_ascii=False)}; window.ONE = true;</script>
<script src="../assets/js/site.js" defer></script>
</body>
</html>
'''
    page = _sin_wa_directo(_sin_wa_directo(page, wa_inm(r)), WA_GEN)
    (ROOT / r['page']).write_text(page, encoding='utf-8')
    BASE = ''

for _r in L:
    detail_page(_r)
print('detalle:', len(L), 'páginas en inmuebles/')


# ---------- landings para Google Ads (una por grupo de anuncios) ----------
# Convención del proyecto: nunca index.html como destino de anuncios; una landing por grupo;
# toda conversión pasa por contactoWhatsApp() (sin enlaces wa.me directos en la landing).
def _codes(pred): return [r['code'] for r in sorted(L, key=lambda r: -r['precio']) if pred(r)]
APTOS = _codes(lambda r: r['tipo'] == 'apartamento')
DUPLEX = ['10315278', '10115051', '9298118']
LANDINGS = [
 dict(file='apartamentos-en-venta-medellin.html', grupo='G1',
      h1='Apartamentos en venta en Medellín y el Valle de Aburrá',
      title='Apartamentos en venta en Medellín | Habitar Propiedad Raíz',
      desc='15 apartamentos en venta en Medellín, Envigado, Sabaneta, Bello, Itagüí y La Estrella, desde $285 millones, con precio, área, estrato y administración. Escríbenos por WhatsApp.',
      lead='Quince apartamentos con precio real, área, alcobas, estrato y cuota de administración, en Medellín y en los municipios del valle. Toca uno, mira sus fotos y escríbenos por el que te guste.',
      codes=APTOS, hero=('10608781', 4, 'Sala del apartamento en Laureles, Medellín'),
      wa='Hola, vi los apartamentos en venta en la web de Habitar y quiero que me ayuden a encontrar uno.',
      otro='Hola, busco apartamento en venta en Medellín o el Valle de Aburrá y quiero que un asesor de Habitar me muestre opciones.',
      faq=[0, 3, 2, 5]),
 dict(file='casas-en-venta-medellin.html', grupo='G2',
      h1='Casas en venta en Medellín y el Valle de Aburrá',
      title='Casas en venta en Medellín | Habitar Propiedad Raíz',
      desc='Casas y dúplex en venta en Medellín, Copacabana, Envigado y Sabaneta con precio, área, alcobas y estrato. Casa unifamiliar en Santa Mónica, casa lote en Copacabana y tres dúplex. WhatsApp directo con el asesor.',
      lead='Una casa unifamiliar reformada en Santa Mónica, una casa lote en Copacabana para construir en altura y tres dúplex en el sur del valle que compiten con cualquier casa. Precio, área y estrato a la vista.',
      codes=['10532518', '9792189'] + DUPLEX, hero=('10532518', 0, 'Casa unifamiliar en Santa Mónica, Medellín'),
      wa='Hola, vi las casas en venta en la web de Habitar y quiero más información.',
      otro='Hola, busco casa en venta en Medellín o el Valle de Aburrá y quiero que un asesor de Habitar me muestre opciones.',
      faq=[0, 3, 4, 5]),
 dict(file='fincas-en-venta-cerca-a-medellin.html', grupo='G3',
      h1='Fincas y casas campestres en venta cerca a Medellín',
      title='Fincas en venta cerca a Medellín: Girardota y Barbosa | Habitar Propiedad Raíz',
      desc='Fincas en venta a menos de una hora de Medellín: 11.100 m² en Barbosa, 3.500 m² y 1.000 m² en Girardota, y casa lote en Copacabana. Precio, tierra, alcobas y garajes. Escríbenos por WhatsApp.',
      lead='Tierra de verdad en el norte del Valle de Aburrá: de 1.000 a 11.100 metros cuadrados, con frutales, quebrada, lago y kiosko, a menos de una hora del centro de Medellín.',
      codes=['8278105', '10305123', '8045865', '9792189'], hero=('8278105', 1, 'Finca en la vereda Popalito, Barbosa'),
      wa='Hola, vi las fincas en venta en la web de Habitar y quiero más información.',
      otro='Hola, busco finca o casa campestre en venta cerca a Medellín y quiero que un asesor de Habitar me muestre opciones.',
      faq=[0, 1, 4, 5]),
 dict(file='apartamentos-en-venta-laureles-calasanz-medellin.html', grupo='G4',
      h1='Apartamentos en venta en Laureles, Calasanz y el occidente de Medellín',
      title='Apartamentos en venta en Laureles y Calasanz, Medellín | Habitar Propiedad Raíz',
      desc='Apartamentos en venta en Laureles, Las Acacias, Cuarta Brigada y Calasanz, casa en Santa Mónica y tres dúplex en Envigado y Sabaneta. Precio, área, estrato y administración. WhatsApp directo con el asesor.',
      lead='Laureles, Las Acacias, Cuarta Brigada y Calasanz: el occidente de Medellín que se camina. Y para quien busca dos niveles, tres dúplex en Envigado y Sabaneta, uno de ellos para estrenar.',
      codes=['10020124', '10608781', '10417405', '10281070', '10532518'] + DUPLEX, hero=('10020124', 2, 'Apartamento en Las Acacias, Laureles, Medellín'),
      wa='Hola, vi los apartamentos en venta en Laureles y Calasanz en la web de Habitar y quiero más información.',
      otro='Hola, busco apartamento en venta en Laureles, Calasanz o el occidente de Medellín y quiero que un asesor de Habitar me muestre opciones.',
      faq=[0, 2, 3, 4]),
 dict(file='inmuebles-en-venta-medellin.html', grupo='G7',
      h1='Inmuebles en venta en Medellín y el Valle de Aburrá',
      title='Inmuebles en venta en Medellín: apartamentos, casas y fincas | Habitar Propiedad Raíz',
      desc='Veinte propiedades en venta en Medellín, Envigado, Sabaneta, Itagüí, La Estrella, Bello, Copacabana, Girardota y Barbosa, desde $285 millones. Precio, área, estrato y administración. Escríbenos por WhatsApp.',
      lead='Apartamentos, casas y fincas de Barbosa a La Estrella, desde $285 millones, publicados con precio real, área, alcobas, estrato y administración. Habitar vende en todo el valle y te acompaña hasta la escritura.',
      codes=[r['code'] for r in sorted(L, key=lambda r: -r['precio'])], hero=('10315278', 5, 'Balcón del dúplex en Aves María, Sabaneta, con vista al Valle de Aburrá'),
      wa='Hola, vi los inmuebles en venta en la web de Habitar y quiero que me ayuden a encontrar el mío.',
      otro='Hola, busco vivienda en venta en Medellín o el Valle de Aburrá y quiero que un asesor de Habitar me muestre opciones.',
      faq=[0, 3, 4, 5]),
]

def landing_page(ld_):
    global BASE
    BASE = ''
    rs = [by[c] for c in ld_['codes']]
    n = len(rs)
    hc, hi, halt = ld_['hero']
    hr = by[hc]
    wa_l = wa(ld_['wa']); wa_o = wa(ld_['otro'])
    cards_l = ''.join(card(i, r) for i, r in enumerate(rs))
    sub = [m for m in mapdata if m['code'] in ld_['codes']]
    faq_l = '\n'.join(f'<details class="pregunta"><summary>{e(FAQ[i][0])}<svg viewBox="0 0 22 22" aria-hidden="true"><path d="M11 3v16M3 11h16"/></svg></summary><p>{e(FAQ[i][1])}</p></details>' for i in ld_['faq'])
    munis = []
    for r in rs:
        if r['ciudad'] not in munis: munis.append(r['ciudad'])
    pmin = min(r['precio'] for r in rs); pmax = max(r['precio'] for r in rs)
    url = SITE + ld_['file']
    ldj = {"@context": "https://schema.org", "@graph": [
        {"@type": "RealEstateAgent", "@id": SITE + "#agencia", "name": "Habitar Propiedad Raíz", "url": SITE, "telephone": "+573003852496", "email": MAIL,
         "address": {"@type": "PostalAddress", "addressLocality": "Medellín", "addressRegion": "Antioquia", "addressCountry": "CO"}, "sameAs": [IG]},
        {"@type": "ItemList", "name": ld_['h1'], "url": url, "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "item": {"@type": "Offer", "name": r['nombre'], "url": SITE + r['page'], "price": r['precio'], "priceCurrency": "COP",
             "itemOffered": {"@type": "Residence", "name": r['nombre'], "address": {"@type": "PostalAddress", "addressLocality": r['ciudad'], "addressRegion": "Antioquia", "addressCountry": "CO"}}}} for i, r in enumerate(rs)]}]}
    nav = _sin_wa_directo(nav_html(''), WA_GEN).replace(f'data-wa="{WA_GEN}"', f'data-wa="{wa_l}"')
    pie = re.sub(r' data-muni="[^"]*"', '', _sin_wa_directo(footer_html('', wa_l), wa_l))
    page = f'''<!DOCTYPE html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(ld_['title'])}</title>
<meta name="description" content="{e(ld_['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(ld_['h1'])} | Habitar Propiedad Raíz">
<meta property="og:description" content="{e(ld_['desc'])}">
<meta property="og:image" content="{SITE}assets/img/inmuebles/{hc}_{hi}_900.webp">
<meta property="og:locale" content="es_CO">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/BricolageGrotesque-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/fonts/fonts.css">
<link rel="stylesheet" href="assets/css/site.css">
<link rel="preload" href="assets/img/inmuebles/{hc}_{hi}_900.webp" as="image" fetchpriority="high">
<script type="application/ld+json">{json.dumps(ldj, ensure_ascii=False)}</script>
<script>document.documentElement.classList.add('js')</script>
{CONV_JS}
</head>
<body class="detalle landing">
<a class="skip" href="#inmuebles">Ir a los inmuebles</a>
{nav}

<main>
<header class="det-head wrap">
  <p class="miga"><a href="index.html">Inicio</a> <span>/</span> <a href="index.html#inmuebles">Inmuebles en venta</a></p>
  <div class="det-top">
    <h1>{e(ld_['h1'])}</h1>
    <div class="det-side">
      <p class="det-precio num">{n} inmuebles</p>
      <p class="det-meta">{e(ld_['lead'])}</p>
      <a class="btn" {_wa_attr(wa_l)}>{ICON_WA}Escribir por WhatsApp</a>
    </div>
  </div>
</header>

<div class="hero-photo" id="hero-photo">
  {img(hc, hi, sizes='100vw', alt=halt, loading='', prio='high')}
  <a class="hero-tag" href="{hr['page']}">
    <span class="precio num">{cop(hr['precio'])}</span><span class="nombre">{e(hr['nombre'])}</span><span class="meta">{e(hr['ciudad'])} · {datos_cortos(hr)}</span><span class="ver">Ver inmueble<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4"/></svg></span>
  </a>
</div>
<div class="hero-facts">
  <div class="rise"><span class="n num" data-count="{n}">{n}</span><span class="l">inmuebles en venta</span></div>
  <div class="rise" data-d="1"><span class="n num" data-count="{len(munis)}">{len(munis)}</span><span class="l">{'municipio' if len(munis) == 1 else 'municipios'} del Valle de Aburrá</span></div>
  <div class="rise" data-d="2"><span class="n num">{cop(pmin)[:-8]} mill.</span><span class="l">el más económico</span></div>
  <div class="rise" data-d="3"><span class="n num">{cop(pmax)[:-8]} mill.</span><span class="l">el más alto</span></div>
</div>

<section class="catalogo wrap" id="inmuebles" aria-labelledby="h-inm">
  <div class="catalogo-head">
    <h2 id="h-inm" class="t-h2 rise">Con precio, área y estrato</h2>
    <p class="t-lead">Toca un inmueble para ver todas sus fotos, sus datos y escribirle al asesor por ese inmueble en concreto.</p>
  </div>
  <div class="cards" id="cards">{cards_l}</div>
</section>

<section class="mapa wrap" id="plano" aria-labelledby="h-plano">
  <div class="grid">
    <div class="mapa-aside">
      <h2 id="h-plano" class="rise">Dónde quedan</h2>
      <p class="mapa-note">{n} {'punto' if n == 1 else 'puntos'} en el plano del valle. Toca uno para ver su ficha.</p>
      <aside class="mapa-ficha" id="mapa-ficha" aria-live="polite"><p class="mapa-ficha-empty">Toca un punto del plano para ver el inmueble.</p></aside>
      <a class="btn" {_wa_attr(wa_l)}>{ICON_WA}Escribir por WhatsApp</a>
    </div>
    <div class="mapa-stage">
      <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="cianotipo" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0.886 0 0 0 0.114  0 0.753 0 0 0.247  0 0 0.451 0 0.549  0 0 0 1 0"/></filter></svg>
      <div id="map" role="region" aria-label="Plano con los inmuebles de esta página"></div>
      <p class="map-fallback" id="map-fallback">El plano se carga con JavaScript. Arriba está la lista completa.</p>
    </div>
  </div>
</section>

<section class="vender wrap" id="otro" aria-labelledby="h-otro">
  <h2 id="h-otro" class="rise">¿Buscas algo distinto?</h2>
  <div class="vender-row">
    <p class="t-lead">Habitar publica cerca de 400 inmuebles en Antioquia. Cuéntanos zona, presupuesto y cuántas alcobas necesitas, y un asesor te manda opciones por WhatsApp el mismo día.</p>
    <a class="btn btn-dark" {_wa_attr(wa_o)}>{ICON_WA}Cuéntanos qué buscas</a>
  </div>
</section>

<section class="preguntas wrap" id="preguntas" aria-labelledby="h-faq">
  <div class="grid">
    <h2 id="h-faq" class="t-h2 rise">Preguntas que nos hacen</h2>
    <div class="preguntas-list">{faq_l}</div>
  </div>
</section>
</main>

{pie}
<div class="wa-bar" id="wa-bar"><span>Habitar</span><a class="btn" {_wa_attr(wa_l)}>{ICON_WA}Escribir por WhatsApp</a></div>

<script>window.INMUEBLES = {json.dumps(sub, ensure_ascii=False)};</script>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''
    (ROOT / ld_['file']).write_text(page, encoding='utf-8')
    return page

for _l in LANDINGS:
    landing_page(_l)
print('landings:', len(LANDINGS), 'páginas en la raíz')


# ---------- sitemap y robots ----------
_hoy = '2026-12-09'
_urls = [SITE] + [SITE + l['file'] for l in LANDINGS] + [SITE + r['page'] for r in L]
with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in _urls:
        f.write(f'  <url><loc>{u}</loc><lastmod>{_hoy}</lastmod></url>\n')
    f.write('</urlset>\n')
with open('robots.txt', 'w', encoding='utf-8') as f:
    f.write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
print(f'sitemap: {len(_urls)} URLs · robots.txt')
