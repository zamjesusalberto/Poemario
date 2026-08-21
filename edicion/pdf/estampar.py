# -*- coding: utf-8 -*-
"""Estampa folios (numero de pagina) y cabeceras corridas (verso: autor,
recto: capitulo actual) sobre el PDF ya paginado, usando el mapa de
capitulo->pagina. No toca las paginas de portadillas (paginas frontales)."""
import argparse, io, json, os
import fitz

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIBRO = json.load(io.open(os.path.join(BASE, 'edicion', 'libro_maestro.json'), encoding='utf-8'))
AUTOR = LIBRO['metadata']['autor'].upper()

FUENTE_ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'IBMPlexSans.ttf')
FUENTE_HEADER = "plexsans"
SIN_HEADER = {'parte-1', 'parte-2', 'indice', 'colofon'}
PAGINA_MUDA = {'blanco-antes-parte-1', 'blanco-antes-parte-2'}  # sin cabecera NI folio


def titulos():
    t = {'el-camino': 'El Camino', 'factores-guerrero': 'El Camino', 'prologo': 'Prólogo'}
    for e in LIBRO['poemas_parte_1']:
        if e['tipo'] == 'poema':
            t[e['id']] = e['titulo']
    for e in LIBRO['poemas_parte_2']:
        if e['tipo'] in ('poema', 'prosa', 'documento'):
            t[e['id']] = e['titulo']
    return t


def construir_rangos(mapa):
    orden = sorted(mapa.items(), key=lambda kv: kv[1])
    rangos = []
    for i, (cid, pag) in enumerate(orden):
        fin = orden[i + 1][1] - 1 if i + 1 < len(orden) else 10 ** 6
        rangos.append((cid, pag, fin))
    return rangos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf_in')
    ap.add_argument('pdf_out')
    ap.add_argument('--mapa', required=True)
    args = ap.parse_args()

    mapa = json.load(io.open(args.mapa, encoding='utf-8'))
    rangos = construir_rangos(mapa)
    inicio_cuerpo = mapa['el-camino']
    inicios = set(mapa.values())
    tit = titulos()

    doc = fitz.open(args.pdf_in)
    ancho, alto = 432.0, 648.0  # 6in x 9in en puntos

    for pno in range(inicio_cuerpo - 1, doc.page_count):
        pagina_fisica = pno + 1
        page = doc[pno]
        recto = pagina_fisica % 2 == 1

        cid_actual = None
        for cid, ini, fin in rangos:
            if ini <= pagina_fisica <= fin:
                cid_actual = cid
                break

        margen_int = 0.85 * 72
        margen_ext = 0.6 * 72
        x_izq = margen_ext if not recto else margen_int
        x_der = ancho - (margen_int if not recto else margen_ext)

        if pagina_fisica not in inicios and cid_actual and cid_actual not in SIN_HEADER:
            texto = AUTOR if not recto else tit.get(cid_actual, '').upper()
            if texto:
                rect = fitz.Rect(x_izq, 0.5 * 72, x_der, 0.5 * 72 + 14)
                align = fitz.TEXT_ALIGN_LEFT if not recto else fitz.TEXT_ALIGN_RIGHT
                page.insert_textbox(rect, texto, fontsize=7.6, fontname=FUENTE_HEADER,
                                     fontfile=FUENTE_ARCHIVO,
                                     color=(0.42, 0.39, 0.33), align=align, render_mode=0)

        if cid_actual not in PAGINA_MUDA:
            folio = str(pagina_fisica)
            rect_f = fitz.Rect(ancho / 2 - 40, alto - 0.55 * 72, ancho / 2 + 40, alto - 0.55 * 72 + 14)
            page.insert_textbox(rect_f, folio, fontsize=8.2, fontname=FUENTE_HEADER,
                                 fontfile=FUENTE_ARCHIVO,
                                 color=(0.42, 0.39, 0.33), align=fitz.TEXT_ALIGN_CENTER)

    doc.save(args.pdf_out, garbage=4, deflate=True)
    print(f'OK {args.pdf_out} | {doc.page_count} paginas | cuerpo desde pag {inicio_cuerpo}')


if __name__ == '__main__':
    main()
