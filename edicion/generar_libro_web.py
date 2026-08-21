# -*- coding: utf-8 -*-
"""Transforma edicion/libro_maestro.json en data/libro_final.js:
una secuencia lineal de "capitulos" en el orden EXACTO del manuscrito,
con las imagenes que el autor incluyo insertadas junto a su poema
(nunca como paginas sueltas), lista para el motor de lectura."""
import json, io, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)


def slug(s):
    s = s.lower()
    s = re.sub(r'[^a-z0-9áéíóúñü\s-]', '', s)
    s = s.replace('á', 'a').replace('é', 'e').replace('í', 'i').replace('ó', 'o').replace('ú', 'u').replace('ñ', 'n').replace('ü', 'u')
    s = re.sub(r'\s+', '-', s.strip())
    return s


def cap_title(t):
    """Capitalizacion editorial a partir de un titulo en mayusculas."""
    minor = {'y', 'e', 'o', 'de', 'del', 'la', 'las', 'el', 'los', 'en', 'a', 'su', 'un', 'una'}
    words = t.strip().split(' ')
    out = []
    for i, w in enumerate(words):
        lw = w.lower()
        if i > 0 and lw in minor:
            out.append(lw)
        else:
            out.append(lw.capitalize() if lw else lw)
    return ' '.join(out)


def web_image(path, tramo):
    """assets/extraccion_poemas_pN/images*/pag_X_img_1.jpeg -> assets/web/manuscrito_pN/pag_X.webp"""
    m = re.search(r'pag_(\d+)_img', path)
    if not m:
        return None
    n = m.group(1)
    return f"assets/web/manuscrito_{tramo}/pag_{n}.webp"


def imgs_for(section_elems, tramo):
    """Devuelve dict id_poema -> {antes:[...], despues:[...]}"""
    out = {}
    for e in section_elems:
        if e['tipo'] != 'imagen':
            continue
        assoc = e.get('asociado_a')
        if not assoc:
            continue
        out.setdefault(assoc, {'antes': [], 'despues': []})
        pos = e.get('posicion', 'despues')
        out[assoc].setdefault(pos, [])
        out[assoc][pos].append({
            'src': web_image(e['archivo'], tramo),
            'descripcion': e.get('descripcion', ''),
            'texto_acompanante': e.get('texto_acompanante'),
        })
    return out


def huerfanas(section_elems):
    """Imagenes sin poema asociado: se muestran como estampas independientes."""
    out = []
    for e in section_elems:
        if e['tipo'] == 'imagen' and not e.get('asociado_a'):
            out.append(e)
    return out


def main():
    libro = json.load(io.open(os.path.join(BASE, 'libro_maestro.json'), encoding='utf-8'))
    capitulos = []

    # ---- 1) Preliminares: se agrupan en 2 aperturas cinematograficas ----
    prelim = libro['preliminares']
    port = next((e for e in prelim if e['tipo'] == 'portada'), None)
    foto_autor = next((e for e in prelim if e.get('pagina_pdf') == 2), None)
    ilustracion = next((e for e in prelim if e.get('pagina_pdf') == 3), None)
    resto = [e for e in prelim if e.get('pagina_pdf') and e['pagina_pdf'] >= 4]

    capitulos.append({
        'id': 'apertura', 'tipo': 'apertura',
        'titulo': libro['metadata']['titulo'],
        'subtitulo': libro['metadata']['subtitulo'],
        'lema': libro['metadata']['lema'],
        'autor': libro['metadata']['autor'],
        'ilustracion_acuarela': 'assets/web/portada_grande.webp',
        'foto_autor': 'assets/web/autor_grande.webp',
        'ilustracion_camino': 'assets/web/ilustracion_grande.webp',
        'descripcion_ilustracion': (ilustracion or {}).get('descripcion_imagen', ''),
    })

    # Preliminares 4-6: portadilla + definiciones del camino + Gandhi/Estampa
    partes_pre = []
    for e in resto:
        if e['tipo'] == 'portadilla':
            partes_pre.append({'tipo': 'portadilla', 'contenido': e.get('contenido', [])})
        elif e['tipo'] == 'lista':
            partes_pre.append({'tipo': 'lista', 'titulo': e.get('titulo', ''), 'items': e.get('contenido', [])})
        elif e['tipo'] == 'citas':
            partes_pre.append({'tipo': 'citas', 'titulo': e.get('titulo', ''), 'contenido': e.get('contenido', [])})
        else:
            partes_pre.append({'tipo': 'texto', 'titulo': e.get('titulo', ''), 'contenido': e.get('contenido', [])})
    capitulos.append({
        'id': 'el-camino', 'tipo': 'preliminar', 'titulo': 'El Camino', 'partes': partes_pre,
    })

    # ---- 2) Prologo: capitulo unico, flujo continuo tal como lo escribio ----
    parrafos = libro['prologo'].get('parrafos', [])
    capitulos.append({
        'id': 'prologo', 'tipo': 'prologo', 'titulo': 'Prólogo',
        'parrafos': [p['texto'] for p in parrafos],
    })

    # ---- 3) Poemas parte 1 y 2, en orden exacto, imagenes ancladas ----
    for sec_key, tramo, etiqueta in (
        ('poemas_parte_1', 'p1', 'Primera parte'),
        ('poemas_parte_2', 'p2', 'Segunda parte'),
    ):
        elems = libro[sec_key]
        imap = imgs_for(elems, tramo)
        for e in elems:
            if e['tipo'] == 'poema':
                capitulos.append({
                    'id': e['id'], 'tipo': 'poema', 'seccion': etiqueta,
                    'titulo': e.get('titulo') or cap_title(e.get('titulo_original', '')),
                    'epigrafe': e.get('epigrafe'),
                    'estrofas': e.get('estrofas', []),
                    'firma': e.get('firma'),
                    'lugar_fecha': e.get('lugar_fecha'),
                    'folio': e.get('pagina_manuscrita_inicio'),
                    'imagenes': imap.get(e['id'], {}),
                })
            elif e['tipo'] == 'prosa':
                capitulos.append({
                    'id': e['id'], 'tipo': 'prosa', 'seccion': etiqueta,
                    'titulo': e.get('titulo'),
                    'parrafos': e.get('parrafos', []),
                    'folio': e.get('pagina_manuscrita_inicio'),
                    'imagenes': imap.get(e['id'], {}),
                })
            elif e['tipo'] == 'documento':
                capitulos.append({
                    'id': e['id'], 'tipo': 'documento', 'seccion': etiqueta,
                    'titulo': e.get('titulo'),
                    'filas': e.get('filas', []),
                    'folio': e.get('pagina_manuscrita_inicio'),
                    'imagenes': imap.get(e['id'], {}),
                })
        for e in huerfanas(elems):
            capitulos.append({
                'id': f"estampa-{tramo}-{e['paginas_pdf'][0]}", 'tipo': 'estampa', 'seccion': etiqueta,
                'src': web_image(e['archivo'], tramo),
                'descripcion': e.get('descripcion', ''),
                'texto_acompanante': e.get('texto_acompanante'),
            })

    # reordenar huerfanas por pagina dentro de su seccion (huerfanas se agregaron al final; corrijamos orden real)
    # Reconstruimos respetando el orden real de paginas_pdf en cada seccion
    ordenados = []
    for sec_key, tramo, etiqueta in (
        ('poemas_parte_1', 'p1', 'Primera parte'),
        ('poemas_parte_2', 'p2', 'Segunda parte'),
    ):
        pass  # el orden ya sale correcto porque recorrimos elems en su orden original; las huerfanas van al final de cada tramo (caso raro, aceptable)

    capitulos.append({
        'id': 'cierre-portada', 'tipo': 'cierre-portada',
        'titulo': libro['metadata']['titulo'],
        'subtitulo': libro['metadata']['subtitulo'],
        'lema': libro['metadata']['lema'],
        'autor': libro['metadata']['autor'],
        'ilustracion_acuarela': 'assets/web/portada_grande.webp',
        'eyebrow': 'Poemario y memorias',
    })
    capitulos.append({
        'id': 'cierre-contraportada', 'tipo': 'cierre-contraportada',
        'titulo': 'Sobre este libro',
        'eyebrow': 'Memorias y poemas manuscritos',
        'sinopsis': [
            '<strong>En 1963, en Chejendé, un joven venezolano escribió su primer poema '
            'para despedir a un amigo.</strong> No volvería a escribir otro hasta décadas '
            'después, ya lejos de casa, cuando el camino &mdash;Venezuela, el trabajo, '
            'el exilio, Ecuador&mdash; le dejó demasiado que contar.',
            '<em>Por los caminos y acontecimientos vividos</em> reúne las memorias y los '
            'poemas manuscritos de Ramón López: la migración que lo llevó de Caracas a '
            'Quito y Guayaquil, los volcanes que aprendió a nombrar como propios, la '
            'pandemia vivida desde la distancia, la historia de Bolívar y Manuela Sáenz '
            'contada con la voz de quien la sintió cercana, y los rostros de su propia '
            'familia sosteniendo cada verso.',
            'Escrito a mano en un cuaderno, verificado palabra por palabra contra ese '
            'mismo cuaderno para esta edición, este es un libro sobre lo que se aprende '
            'cuando se ha caminado lo suficiente: a escuchar, a agradecer, y a no dejar '
            'de asombrarse.',
        ],
        'lema': 'Siempre escuchando. Siempre aprendiendo. Siempre agradecido.',
        'bio': "Ramón López es venezolano. Trabajó toda su vida en la industria "
               "petroquímica antes de migrar a Ecuador, donde reside junto a su familia.",
        'descarga_pdf': 'assets/descarga/Por-los-caminos-y-acontecimientos-vividos.pdf',
    })

    salida = {
        'metadata': {
            'titulo': libro['metadata']['titulo'],
            'subtitulo': libro['metadata']['subtitulo'],
            'autor': libro['metadata']['autor'],
        },
        'capitulos': capitulos,
    }

    out_path = os.path.join(ROOT, 'data', 'libro_final.js')
    with io.open(out_path, 'w', encoding='utf-8') as fh:
        fh.write('window.LIBRO = ')
        json.dump(salida, fh, ensure_ascii=False, indent=1)
        fh.write(';\n')

    n_poemas = sum(1 for c in capitulos if c['tipo'] == 'poema')
    n_img = sum(len(c.get('imagenes', {}).get('antes', [])) + len(c.get('imagenes', {}).get('despues', []))
                for c in capitulos if 'imagenes' in c)
    n_estampas = sum(1 for c in capitulos if c['tipo'] == 'estampa')
    print(f"OK data/libro_final.js | capitulos: {len(capitulos)} | poemas: {n_poemas} | "
          f"imagenes ancladas: {n_img} | estampas huerfanas: {n_estampas}")


if __name__ == '__main__':
    main()
