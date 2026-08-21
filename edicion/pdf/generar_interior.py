# -*- coding: utf-8 -*-
"""Genera edicion/pdf/interior.html: el interior completo del libro listo
para imprenta (6x9", KDP), a partir de edicion/libro_maestro.json.

Si se pasa --mapa mapa_paginas.json, usa esos numeros de pagina reales
para rellenar el indice (segunda pasada). Sin --mapa, el indice se genera
con espacio en blanco (primera pasada, para poder medir la paginacion)."""
import argparse, io, json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIBRO = json.load(io.open(os.path.join(BASE, 'edicion', 'libro_maestro.json'), encoding='utf-8'))


def esc(s):
    return (str(s or '')
            .replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def img_original(archivo):
    """Ruta a la copia optimizada para imprenta (~450dpi a su tamano maximo de despliegue).
    Nombrado con prefijo de tramo (p1_/p2_) para evitar colisiones entre paginas
    con el mismo numero en distintos PDF de origen."""
    tramo = 'p2' if 'extraccion_poemas_p2' in archivo else 'p1'
    nombre = f"{tramo}_" + os.path.basename(archivo).replace('.jpeg', '.jpg')
    return '../../assets/imprenta/' + nombre


def marca(cid):
    return f'<span class="marca-cap">MARCA¤{esc(cid)}¤FIN</span>'


def recortes_html(lista):
    if not lista:
        return ''
    out = []
    for im in lista:
        cap = im.get('descripcion', '')
        txt = im.get('texto_acompanante')
        out.append(
            '<figure class="recorte-imp">'
            f'<img src="{img_original(im["archivo"])}" alt="{esc(cap)}">'
            + (f'<figcaption>{esc(cap)}</figcaption>' if cap else '') +
            (f'<div class="recorte-cita">&ldquo;{esc(txt)}&rdquo;</div>' if txt else '') +
            '</figure>'
        )
    return ''.join(out)


def imgs_por_poema(elems):
    out = {}
    for e in elems:
        if e['tipo'] != 'imagen' or not e.get('asociado_a'):
            continue
        out.setdefault(e['asociado_a'], {'antes': [], 'despues': []})
        out[e['asociado_a']].setdefault(e.get('posicion', 'despues'), [])
        out[e['asociado_a']][e.get('posicion', 'despues')].append(e)
    return out


def render_poema(e, imgs):
    im = imgs.get(e['id'], {})
    estrofas = ''.join(
        '<div class="estrofa-imp">' +
        (f'<span class="num-estrofa">{esc(est["numero"])}</span>' if est.get('numero') else '') +
        ''.join(f'<p class="verso-imp">{esc(v)}</p>' for v in est['versos']) +
        '</div>'
        for est in e.get('estrofas', [])
    )
    cierre = ''
    if e.get('firma') or e.get('lugar_fecha'):
        cierre = '<div class="cierre-imp">' + \
            (f'<span>{esc(e["firma"])}</span>' if e.get('firma') else '') + \
            (f'<span class="lugar-fecha-imp">{esc(e["lugar_fecha"])}</span>' if e.get('lugar_fecha') else '') + \
            '</div>'
    return (
        f'<section class="capitulo-imp" data-titulo="{esc(e.get("titulo"))}">' +
        marca(e['id']) +
        f'<h1 class="titulo-imp">{esc(e.get("titulo"))}</h1>' +
        (f'<p class="epigrafe-imp">{esc(e["epigrafe"])}</p>' if e.get('epigrafe') else '') +
        recortes_html(im.get('antes')) +
        estrofas +
        recortes_html(im.get('despues')) +
        cierre +
        '</section>'
    )


def render_prosa(e, imgs):
    im = imgs.get(e['id'], {})
    parrafos = ''.join(f'<p class="parrafo-imp">{esc(p)}</p>' for p in e.get('parrafos', []))
    return (
        f'<section class="capitulo-imp" data-titulo="{esc(e.get("titulo"))}">' +
        marca(e['id']) +
        f'<h1 class="titulo-imp titulo-imp-chico">{esc(e.get("titulo"))}</h1>' +
        recortes_html(im.get('antes')) + parrafos + recortes_html(im.get('despues')) +
        '</section>'
    )


def render_documento(e, imgs):
    im = imgs.get(e['id'], {})
    filas = ''.join(f'<p class="fila-imp">{esc(f)}</p>' for f in e.get('filas', []))
    return (
        f'<section class="capitulo-imp" data-titulo="{esc(e.get("titulo"))}">' +
        marca(e['id']) +
        f'<h1 class="titulo-imp titulo-imp-chico">{esc(e.get("titulo"))}</h1>' +
        recortes_html(im.get('antes')) + filas + recortes_html(im.get('despues')) +
        '</section>'
    )


def render_el_camino():
    partes = LIBRO['preliminares']
    portadilla = next(p for p in partes if p['tipo'] == 'portadilla')
    lista = next(p for p in partes if p['tipo'] == 'lista')
    citas = next(p for p in partes if p['tipo'] == 'citas')
    items = [re.sub(r'^[A-ZÑ]{1,2}\)\s*', '', it) for it in lista['contenido']]
    html = (
        '<section class="capitulo-imp" data-titulo="El Camino">' +
        marca('el-camino') +
        '<p class="portadilla-imp">' + '<br>'.join(esc(l) for l in portadilla['contenido']) + '</p>' +
        f'<h1 class="titulo-imp">{esc(lista.get("titulo","Definiciones del Camino"))}</h1>' +
        '<ol class="lista-imp">' + ''.join(f'<li>{esc(it)}</li>' for it in items) + '</ol>' +
        '</section>'
    )
    html += (
        '<section class="capitulo-imp" data-titulo="Factores y Estampa de guerrero">' +
        marca('factores-guerrero') +
        f'<h2 class="subtitulo-imp">{esc(citas.get("titulo",""))}</h2>' +
        ''.join(f'<p class="cita-imp">{esc(l)}</p>' for l in citas['contenido']) +
        '</section>'
    )
    return html


def render_prologo():
    par = LIBRO['prologo']
    parrafos = ''.join(f'<p class="parrafo-imp">{esc(p["texto"])}</p>' for p in par['parrafos'])
    return (
        '<section class="capitulo-imp" data-titulo="Prólogo">' +
        marca('prologo') +
        '<h1 class="titulo-imp">Prólogo</h1>' +
        parrafos +
        '</section>'
    )


def render_parte(numero, titulo, subtitulo, cid):
    return (
        f'<section class="parte-divisoria" data-titulo="{esc(titulo)}">' +
        marca(cid) +
        f'<span class="parte-numero">{numero}</span>' +
        f'<h1 class="parte-titulo">{esc(titulo)}</h1>' +
        f'<p class="parte-subtitulo">{esc(subtitulo)}</p>' +
        '</section>'
    )


def render_indice(mapa):
    def num(cid):
        if not mapa or cid not in mapa:
            return ''
        return str(mapa[cid])

    filas = []
    filas.append(('el-camino', 'El Camino'))
    filas.append(('prologo', 'Prólogo'))
    p1 = [e for e in LIBRO['poemas_parte_1'] if e['tipo'] == 'poema']
    p2 = [e for e in LIBRO['poemas_parte_2'] if e['tipo'] in ('poema', 'prosa', 'documento')]

    def fila(cid, titulo, indent=False):
        cls = 'indice-fila indice-poema' if indent else 'indice-fila'
        return (f'<div class="{cls}"><span class="indice-titulo">{esc(titulo)}</span>'
                f'<span class="indice-puntos"></span><span class="indice-num">{num(cid)}</span></div>')

    partes = []
    partes.append(fila('el-camino', 'El Camino'))
    partes.append(fila('prologo', 'Prólogo'))
    partes.append('<div class="indice-parte">Parte primera — Poemas</div>')
    for e in p1:
        partes.append(fila(e['id'], e['titulo'], indent=True))
    partes.append('<div class="indice-parte">Parte segunda — Poemas</div>')
    for e in p2:
        partes.append(fila(e['id'], e['titulo'], indent=True))

    return (
        '<section class="pagina-frontal indice-pagina" data-titulo="Índice">' +
        marca('indice') +
        '<h1 class="titulo-indice">Índice</h1>' +
        ''.join(partes) +
        '</section>'
    )


def render_frontmatter():
    meta = LIBRO['metadata']
    anio = '2026'
    half = (
        '<section class="pagina-frontal media-titulo">' +
        f'<p class="media-titulo-texto">{esc(meta["titulo"])}</p>' +
        '</section>'
    )
    frontispicio = (
        '<section class="pagina-frontal frontispicio">' +
        '<img src="../../ilustracion.jpg" alt="Selección del camino más apropiado">' +
        '</section>'
    )
    portada_interior = (
        '<section class="pagina-frontal portada-interior">' +
        f'<p class="pi-subtitulo">{esc(meta["subtitulo"])}</p>' +
        f'<h1 class="pi-titulo">{esc(meta["titulo"])}</h1>' +
        f'<p class="pi-genero">Poemario y memorias</p>' +
        f'<p class="pi-autor">{esc(meta["autor"])}</p>' +
        '</section>'
    )
    copyright_pg = (
        '<section class="pagina-frontal copyright-pagina">' +
        f'<p>&copy; {anio} {esc(meta["autor"])}</p>' +
        '<p>Todos los derechos reservados. Ninguna parte de esta publicación '
        'puede ser reproducida, distribuida o transmitida por ningún medio sin '
        'la autorización previa del autor.</p>' +
        '<p class="cr-nota">Edición digital preparada a partir del manuscrito original, '
        'verificada palabra por palabra contra el cuaderno del autor.</p>' +
        '</section>'
    )
    dedicatoria = (
        '<section class="pagina-frontal dedicatoria-pagina">' +
        ''.join(f'<p class="lema-imp">{esc(l)}</p>' for l in meta.get('lema', [])) +
        '</section>'
    )
    return half + frontispicio + portada_interior + copyright_pg + dedicatoria


def render_colofon():
    meta = LIBRO['metadata']
    return (
        '<section class="pagina-frontal colofon">' +
        marca('colofon') +
        f'<p class="colofon-titulo">{esc(meta["titulo"])}</p>' +
        f'<p>{esc(meta["autor"])}</p>' +
        '<p class="colofon-nota">Compuesto en Fraunces, Literata, Caveat e IBM Plex Sans.</p>' +
        '</section>'
    )


def construir(mapa, blank_antes=None):
    blank_antes = blank_antes or set()
    p1 = [e for e in LIBRO['poemas_parte_1'] if e['tipo'] == 'poema']
    imgs1 = imgs_por_poema(LIBRO['poemas_parte_1'])
    p2 = LIBRO['poemas_parte_2']
    imgs2 = imgs_por_poema(p2)

    def blanco(cid):
        return f'<div class="pagina-en-blanco">{marca(cid)}</div>'

    cuerpo = []
    cuerpo.append(render_el_camino())
    cuerpo.append(render_prologo())
    if 'parte-1' in blank_antes:
        cuerpo.append(blanco('blanco-antes-parte-1'))
    cuerpo.append(render_parte('I', 'Poemas', 'Parte primera', 'parte-1'))
    for e in p1:
        cuerpo.append(render_poema(e, imgs1))
    if 'parte-2' in blank_antes:
        cuerpo.append(blanco('blanco-antes-parte-2'))
    cuerpo.append(render_parte('II', 'Poemas', 'Parte segunda', 'parte-2'))
    for e in p2:
        if e['tipo'] == 'poema':
            cuerpo.append(render_poema(e, imgs2))
        elif e['tipo'] == 'prosa':
            cuerpo.append(render_prosa(e, imgs2))
        elif e['tipo'] == 'documento':
            cuerpo.append(render_documento(e, imgs2))

    html = (
        '<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">'
        '<link rel="stylesheet" href="imprenta.css"></head><body>'
        + render_frontmatter()
        + render_indice(mapa)
        + ''.join(cuerpo)
        + render_colofon()
        + '</body></html>'
    )
    return html


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mapa', default=None)
    ap.add_argument('--blank-antes', default='')
    args = ap.parse_args()
    mapa = None
    if args.mapa and os.path.exists(args.mapa):
        mapa = json.load(io.open(args.mapa, encoding='utf-8'))
    blank_antes = set(x for x in args.blank_antes.split(',') if x)
    html = construir(mapa, blank_antes)
    out = os.path.join(BASE, 'edicion', 'pdf', 'interior.html')
    io.open(out, 'w', encoding='utf-8').write(html)
    print('OK', out, len(html), 'bytes', '| con mapa' if mapa else '| sin mapa (primera pasada)')


if __name__ == '__main__':
    main()
