# -*- coding: utf-8 -*-
"""Genera el audiolibro capitulo por capitulo a partir de data/libro_final.js,
con voz neuronal en espanol (edge-tts) y un mapa de tiempos por segmento
(titulo/epigrafe/estrofa/parrafo) para sincronizar resaltado de texto.

Uso:
  python generar_audio.py --caps homenaje-a-un-amigo,prologo
  python generar_audio.py --caps all
  python generar_audio.py --grupo poemas_parte_1

Es IDEMPOTENTE: si assets/audiolibro/<id>/capitulo.mp3 y timing.json ya
existen, el capitulo se salta (usa --forzar para regenerar).
"""
import argparse, asyncio, io, json, os, re, subprocess, sys

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_JS = os.path.join(BASE, 'data', 'libro_final.js')
OUT_DIR = os.path.join(BASE, 'assets', 'audiolibro')
VOZ = 'es-VE-SebastianNeural'
RATE = '-6%'
SR = 24000

NUM_ROMANOS = {'I':1,'II':2,'III':3,'IV':4,'V':5,'VI':6,'VII':7,'VIII':8,'IX':9,'X':10,
               'XI':11,'XII':12,'XIII':13,'XIV':14,'XV':15,'XVI':16,'XVII':17,'XVIII':18,'XIX':19,'XX':20}


def cargar_libro():
    txt = io.open(DATA_JS, encoding='utf-8').read()
    payload = txt[len('window.LIBRO = '):].rstrip().rstrip(';')
    return json.loads(payload)


def limpia(t):
    t = re.sub(r'\s+', ' ', t or '').strip()
    return t


def segmentos_de(cap):
    """Devuelve [(tag, texto)] en el orden en que deben narrarse."""
    segs = []
    tipo = cap['tipo']
    if tipo == 'apertura':
        segs.append(('titulo', cap['titulo']))
        segs.append(('subtitulo', cap['subtitulo']))
        segs.append(('lema', '. '.join(cap['lema'])))
        segs.append(('autor', 'Por ' + cap['autor']))
    elif tipo == 'preliminar':
        segs.append(('titulo', cap['titulo']))
        for i, p in enumerate(cap['partes']):
            if p['tipo'] == 'portadilla':
                segs.append((f'parte-{i}', '. '.join(p['contenido'])))
            elif p['tipo'] == 'lista':
                items = [re.sub(r'^[A-Z]{1,2}\)\s*', '', it) for it in p['items']]
                segs.append((f'parte-{i}', (p.get('titulo','') + '. ' + '. '.join(items)).strip()))
            else:
                contenido = p.get('contenido', [])
                segs.append((f'parte-{i}', (p.get('titulo','') + '. ' + '. '.join(contenido)).strip()))
    elif tipo == 'prologo':
        segs.append(('titulo', cap['titulo']))
        for i, par in enumerate(cap['parrafos']):
            segs.append((f'parrafo-{i}', par))
    elif tipo == 'poema':
        segs.append(('titulo', cap['titulo']))
        if cap.get('epigrafe'):
            segs.append(('epigrafe', cap['epigrafe']))
        for e in cap.get('estrofas', []):
            num = e.get('numero')
            texto = '. '.join(e['versos'])
            segs.append((f'estrofa-{num}' if num else 'estrofa', texto))
        cierre = ' '.join([x for x in [cap.get('firma'), cap.get('lugar_fecha')] if x])
        if cierre:
            segs.append(('cierre', cierre))
    elif tipo in ('prosa',):
        segs.append(('titulo', cap['titulo']))
        for i, par in enumerate(cap.get('parrafos', [])):
            segs.append((f'parrafo-{i}', par))
    elif tipo == 'documento':
        segs.append(('titulo', cap['titulo']))
        texto = '. '.join(cap.get('filas', []))
        segs.append(('contenido', texto))
    return [(tag, limpia(txt)) for tag, txt in segs if limpia(txt)]


async def sintetiza(texto, destino, intentos=3):
    import edge_tts
    for i in range(intentos):
        try:
            comm = edge_tts.Communicate(texto, voice=VOZ, rate=RATE)
            await comm.save(destino)
            if os.path.getsize(destino) > 200:
                return True
        except Exception as e:
            if i == intentos - 1:
                print(f'  ! fallo TTS tras {intentos} intentos: {e}', file=sys.stderr)
                return False
            await asyncio.sleep(1.5 * (i + 1))
    return False


def duracion(mp3):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                         '-of', 'default=noprint_wrappers=1:nokey=1', mp3],
                        capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def genera_silencio(destino, seg):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi',
                     '-i', f'anullsrc=r={SR}:cl=mono', '-t', str(seg),
                     '-q:a', '9', destino], check=True)


def concatena(rutas, destino):
    lista = destino + '.filelist.txt'
    with io.open(lista, 'w', encoding='utf-8') as fh:
        for r in rutas:
            fh.write("file '" + os.path.abspath(r).replace("'", "'\\''") + "'\n")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0',
                     '-i', lista, '-acodec', 'libmp3lame', '-ar', str(SR), '-ac', '1',
                     '-b:a', '48k', destino], check=True)
    os.remove(lista)


SEM = asyncio.Semaphore(3)


async def genera_capitulo(cap, forzar=False):
    cid = cap['id']
    outdir = os.path.join(OUT_DIR, cid)
    mp3_final = os.path.join(outdir, 'capitulo.mp3')
    timing_final = os.path.join(outdir, 'timing.json')
    if not forzar and os.path.exists(mp3_final) and os.path.exists(timing_final):
        print(f'= {cid}: ya existe, se omite')
        return

    os.makedirs(outdir, exist_ok=True)
    segs = segmentos_de(cap)
    if not segs:
        print(f'= {cid}: sin texto para narrar, se omite')
        return

    tmp = os.path.join(outdir, 'tmp')
    os.makedirs(tmp, exist_ok=True)
    silencio_corto = os.path.join(tmp, 'sil_corto.mp3')
    silencio_largo = os.path.join(tmp, 'sil_largo.mp3')
    if not os.path.exists(silencio_corto):
        genera_silencio(silencio_corto, 0.55)
    if not os.path.exists(silencio_largo):
        genera_silencio(silencio_largo, 1.0)

    rutas_segmento = []
    async def hacer(i, tag, texto):
        async with SEM:
            dest = os.path.join(tmp, f'{i:03d}.mp3')
            if not os.path.exists(dest) or os.path.getsize(dest) < 200:
                ok = await sintetiza(texto, dest)
                if not ok:
                    return None
            return dest

    resultados = await asyncio.gather(*[hacer(i, tag, txt) for i, (tag, txt) in enumerate(segs)])

    partes = []
    marcas = []
    cursor = 0.0
    for i, ((tag, texto), ruta) in enumerate(zip(segs, resultados)):
        if not ruta:
            print(f'  ! {cid}: segmento {tag} fallo, se omite del audio')
            continue
        dur = duracion(ruta)
        marcas.append({'seg': tag, 'inicio': round(cursor, 2), 'fin': round(cursor + dur, 2)})
        partes.append(ruta)
        cursor += dur
        pausa = silencio_largo if tag in ('titulo', 'epigrafe', 'cierre') else silencio_corto
        pausa_dur = 1.0 if pausa == silencio_largo else 0.55
        if i < len(segs) - 1:
            partes.append(pausa)
            cursor += pausa_dur

    if not partes:
        print(f'  ! {cid}: no se genero audio')
        return

    concatena(partes, mp3_final)
    with io.open(timing_final, 'w', encoding='utf-8') as fh:
        json.dump({'id': cid, 'voz': VOZ, 'duracion': round(cursor, 2), 'segmentos': marcas}, fh, ensure_ascii=False, indent=1)

    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)

    print(f'+ {cid}: {round(cursor,1)}s, {len(marcas)} segmentos')


async def main_async(ids, forzar):
    libro = cargar_libro()
    mapa = {c['id']: c for c in libro['capitulos']}
    faltantes = [i for i in ids if i not in mapa]
    if faltantes:
        print('IDs no encontrados:', faltantes, file=sys.stderr)
    for cid in ids:
        if cid not in mapa:
            continue
        await genera_capitulo(mapa[cid], forzar=forzar)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--caps', default='all', help='ids separados por coma, o "all"')
    ap.add_argument('--grupo', default=None, help='preliminares|prologo|poemas_parte_1|poemas_parte_2')
    ap.add_argument('--forzar', action='store_true')
    args = ap.parse_args()

    libro = cargar_libro()
    if args.grupo:
        if args.grupo == 'preliminares':
            ids = [c['id'] for c in libro['capitulos'] if c['tipo'] in ('apertura', 'preliminar')]
        elif args.grupo == 'prologo':
            ids = [c['id'] for c in libro['capitulos'] if c['tipo'] == 'prologo']
        else:
            ids = [c['id'] for c in libro['capitulos'] if c.get('seccion') == ('Primera parte' if args.grupo == 'poemas_parte_1' else 'Segunda parte')]
    elif args.caps == 'all':
        ids = [c['id'] for c in libro['capitulos']]
    else:
        ids = [x.strip() for x in args.caps.split(',') if x.strip()]

    os.makedirs(OUT_DIR, exist_ok=True)
    asyncio.run(main_async(ids, args.forzar))


if __name__ == '__main__':
    main()
