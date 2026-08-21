# -*- coding: utf-8 -*-
"""Consolida los 5 tramos editados en edicion/libro_maestro.json
y genera edicion/notas_editoriales.md para revisión del autor/editor."""
import json, io, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
F = lambda *p: os.path.join(BASE, *p)

def load(name):
    with io.open(F('fuentes', name), encoding='utf-8') as fh:
        return json.load(fh)

prologo = load('prologo_editado.json')
p1a, p1b = load('poemas_p1a.json'), load('poemas_p1b.json')
p2a, p2b = load('poemas_p2a.json'), load('poemas_p2b.json')

libro = {
    "metadata": {
        "titulo": "Por los caminos y acontecimientos vividos",
        "subtitulo": "Poemario",
        "autor": "Ramón López",
        "lema": ["Siempre escuchando", "Siempre aprendiendo", "Siempre agradecido"],
        "edicion": "Edición maestra digital",
        "regla_de_oro": "Fidelidad total al manuscrito; solo correcciones ortográficas documentadas",
        "fuentes": ["Poemario parte 1.pdf", "Poemas parte 1.pdf", "poemas parte 2 final.pdf"],
    },
    "preliminares": prologo.get('preliminares', []),
    "prologo": prologo.get('prologo', {}),
    "poemas_parte_1": p1a['elementos'] + p1b['elementos'],
    "poemas_parte_2": p2a['elementos'] + p2b['elementos'],
}

# ---- validaciones ----
errores = []

def check_cobertura(elementos, total, etiqueta):
    vistos = set()
    for e in elementos:
        for p in e.get('paginas_pdf', []):
            vistos.add(int(p))
    faltan = sorted(set(range(1, total + 1)) - vistos)
    if faltan:
        errores.append(f"{etiqueta}: páginas sin cubrir: {faltan}")

check_cobertura(libro['poemas_parte_1'], 62, 'poemas_parte_1')
check_cobertura(libro['poemas_parte_2'], 57, 'poemas_parte_2')

pag_prologo = set()
for par in libro['prologo'].get('parrafos', []):
    for p in par.get('paginas_fuente', []):
        pag_prologo.add(int(p))
faltan_pro = sorted(set(range(7, 40)) - pag_prologo)
if faltan_pro:
    errores.append(f"prologo: páginas sin cubrir: {faltan_pro}")

ids = [e['id'] for sec in ('poemas_parte_1', 'poemas_parte_2') for e in libro[sec] if e.get('id')]
dup = sorted({i for i in ids if ids.count(i) > 1})
if dup:
    errores.append(f"ids duplicados entre tramos: {dup}")

# ---- notas editoriales ----
def todas_notas():
    out = []
    for sec, elems in (('Preliminares', libro['preliminares']),):
        for e in elems:
            for n in e.get('notas', []) or []:
                out.append(('Preliminares', e.get('titulo') or e.get('tipo'), n))
    for n in libro['prologo'].get('notas', []) or []:
        out.append(('Prólogo', 'Prólogo', n))
    for sec_nombre, elems in (('Poemas I', libro['poemas_parte_1']), ('Poemas II', libro['poemas_parte_2'])):
        for e in elems:
            for n in e.get('notas', []) or []:
                out.append((sec_nombre, e.get('titulo') or e.get('id') or e.get('tipo'), n))
    return out

notas = todas_notas()
conteo = {}
for _, _, n in notas:
    conteo[n.get('confianza', 'sin')] = conteo.get(n.get('confianza', 'sin'), 0) + 1

lineas = [
    "# Notas editoriales — Edición maestra",
    "",
    "Toda corrección no trivial aplicada al manuscrito, para revisión de Ramón López.",
    f"\nTotal: **{len(notas)}** notas — " + ", ".join(f"{k}: {v}" for k, v in sorted(conteo.items())),
    "",
]
for nivel, titulo_nivel in (('revisar', '⚠️ PENDIENTES DE CONFIRMAR CON EL AUTOR'),
                            ('media', 'Confianza media (conviene confirmar)'),
                            ('alta', 'Confianza alta (correcciones inequívocas)')):
    grupo = [(s, t, n) for s, t, n in notas if n.get('confianza') == nivel]
    if not grupo:
        continue
    lineas += [f"\n## {titulo_nivel} ({len(grupo)})\n"]
    for s, t, n in grupo:
        pag = n.get('pagina', '?')
        lineas.append(f"- **[{s} · {t} · pág {pag}]** «{n.get('original','')}» → «{n.get('editado','')}» — {n.get('razon','')}")

with io.open(F('notas_editoriales.md'), 'w', encoding='utf-8') as fh:
    fh.write("\n".join(lineas) + "\n")

with io.open(F('libro_maestro.json'), 'w', encoding='utf-8') as fh:
    json.dump(libro, fh, ensure_ascii=False, indent=2)

n_poemas = sum(1 for s in ('poemas_parte_1', 'poemas_parte_2') for e in libro[s] if e.get('tipo') == 'poema')
n_versos = sum(len(est.get('versos', [])) for s in ('poemas_parte_1', 'poemas_parte_2')
               for e in libro[s] if e.get('tipo') == 'poema' for est in e.get('estrofas', []))
print(f"OK libro_maestro.json | poemas: {n_poemas} | versos: {n_versos} | parrafos prologo: {len(libro['prologo'].get('parrafos', []))} | notas: {len(notas)} {conteo}")
if errores:
    print("ERRORES DE COBERTURA:")
    for e in errores:
        print(" -", e)
    sys.exit(1)
print("Cobertura completa: todas las páginas del manuscrito están representadas.")
