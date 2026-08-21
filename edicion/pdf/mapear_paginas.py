# -*- coding: utf-8 -*-
"""Escanea un PDF renderizado en busca de las marcas invisibles MARCA¤id¤FIN
y produce un JSON {id: numero_de_pagina_fisica_1indexado}."""
import argparse, io, json, re, sys
import fitz

PAT = re.compile(r'MARCA¤([^¤]+)¤FIN')


def mapear(pdf_path):
    doc = fitz.open(pdf_path)
    mapa = {}
    orden = []
    for i in range(doc.page_count):
        texto = doc[i].get_text()
        for m in PAT.finditer(texto):
            cid = m.group(1)
            if cid not in mapa:
                mapa[cid] = i + 1
                orden.append(cid)
    doc.close()
    return mapa, orden, doc.page_count if False else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('--out', required=True)
    args = ap.parse_args()
    mapa, orden, _ = mapear(args.pdf)
    doc = fitz.open(args.pdf)
    total = doc.page_count
    doc.close()
    io.open(args.out, 'w', encoding='utf-8').write(json.dumps(mapa, ensure_ascii=False, indent=1))
    print(f'OK {len(mapa)} capitulos mapeados de {total} paginas totales -> {args.out}')
    print('primeros:', orden[:5], '... ultimos:', orden[-3:])


if __name__ == '__main__':
    main()
