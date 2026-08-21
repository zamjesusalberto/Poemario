"""
Genera "Camino al amanecer" -- pista ambiental generativa, calida y esperanzadora.

Do mayor. Pad de osciladores senoidales detunados con LFO de respiracion lenta,
sobre una progresion de acordes muy lenta (C - F - Am - G) que se superpone
suavemente (crossfade por ventanas), mas escasos punteos tipo kalimba en
escala pentatonica mayor de Do, cayendo de forma esporadica (proceso de
Poisson). Sin percusion, sin pulso fijo (rubato).

Salida:
  C:/Poemario_digital/assets/audio/camino-al-amanecer.mp3
  C:/Poemario_digital/assets/audio/camino-al-amanecer.opus
"""

import os
import numpy as np

from audio_utils import (
    SR, t_array, pad_layer, pluck_tone, normalize_peak, fade_in_out,
    check_signal, write_wav, export_ffmpeg, equal_power_pan, note_freq,
)

DURATION_S = 215.0
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "audio")
OUT_DIR = os.path.normpath(OUT_DIR)

BASE = 261.63  # C4

# Acordes en semitonos relativos a Do4, formando C - F - Am - G
CHORDS = [
    [0, 4, 7],       # C  mayor (C E G)
    [5, 9, 12],      # F  mayor (F A C)
    [9, 12, 16],     # Am (A C E)
    [7, 11, 14],     # G  mayor (G B D)
]

# Escala pentatonica mayor de Do (semitonos desde Do4), dos octavas
PENTATONIC = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21]


def build_pad(duration_s, seed):
    n_chords = len(CHORDS)
    block_len = duration_s / n_chords
    crossfade = 9.0  # segundos de solapamiento entre acordes

    n_total = int(duration_s * SR)
    out = np.zeros(n_total)
    rng = np.random.default_rng(seed)

    for i, chord in enumerate(CHORDS):
        start = i * block_len
        end = start + block_len
        seg_start = max(0.0, start - (crossfade / 2 if i > 0 else 0.0))
        seg_end = min(duration_s, end + (crossfade / 2 if i < n_chords - 1 else 0.0))
        seg_dur = seg_end - seg_start

        freqs = [note_freq(BASE, s - 12) for s in chord]  # octava baja, calido
        freqs += [note_freq(BASE, s) for s in chord]      # octava principal

        layer = pad_layer(freqs, seg_dur, sr=SR, detune_cents=7.0, layers=3,
                           lfo_rate=rng.uniform(0.05, 0.1), lfo_depth=0.08,
                           seed=rng.integers(0, 1_000_000))

        n_seg = len(layer)
        n_att = int((crossfade / 2) * SR) if i > 0 else int(3.0 * SR)
        n_rel = int((crossfade / 2) * SR) if i < n_chords - 1 else int(3.0 * SR)
        n_att = min(n_att, n_seg // 2)
        n_rel = min(n_rel, n_seg - n_att)
        n_sus = n_seg - n_att - n_rel

        att = 0.5 * (1 - np.cos(np.linspace(0, np.pi, max(n_att, 1))))
        rel = 0.5 * (1 + np.cos(np.linspace(0, np.pi, max(n_rel, 1))))
        window = np.concatenate([att, np.ones(max(n_sus, 0)), rel])[:n_seg]

        layer *= window

        idx0 = int(seg_start * SR)
        idx1 = idx0 + n_seg
        if idx1 > n_total:
            layer = layer[: n_total - idx0]
            idx1 = n_total
        out[idx0:idx1] += layer

    return out


def build_plucks(duration_s, seed):
    rng = np.random.default_rng(seed)
    n_total = int(duration_s * SR)
    left = np.zeros(n_total)
    right = np.zeros(n_total)

    t_cursor = 6.0
    while t_cursor < duration_s - 8.0:
        gap = rng.uniform(5.0, 13.0)
        t_cursor += gap
        if t_cursor >= duration_s - 8.0:
            break

        semis = rng.choice(PENTATONIC)
        octave_shift = rng.choice([0, 12])
        freq = note_freq(BASE, semis + octave_shift)

        dur = rng.uniform(2.0, 3.6)
        decay = rng.uniform(1.5, 2.6)
        amp = rng.uniform(0.35, 0.75)
        tone = pluck_tone(freq, dur, sr=SR, decay_rate=decay, brightness=0.22,
                           seed=rng.integers(0, 1_000_000)) * amp

        pan = rng.uniform(-0.6, 0.6)
        tl, tr = equal_power_pan(tone, pan)

        idx0 = int(t_cursor * SR)
        idx1 = idx0 + len(tone)
        if idx1 > n_total:
            tl = tl[: n_total - idx0]
            tr = tr[: n_total - idx0]
            idx1 = n_total
        left[idx0:idx1] += tl
        right[idx0:idx1] += tr

    return left, right


def main():
    print("Generando 'Camino al amanecer'...")
    pad_L = build_pad(DURATION_S, seed=101)
    pad_R = build_pad(DURATION_S, seed=202)

    pl, pr = build_plucks(DURATION_S, seed=303)

    left = pad_L * 0.85 + pl
    right = pad_R * 0.85 + pr

    stereo = np.stack([left, right], axis=1)
    stereo = normalize_peak(stereo, target_db=-3.0)
    stereo = fade_in_out(stereo, sr=SR, fade_in_s=3.0, fade_out_s=3.0)

    check_signal(stereo.reshape(-1), "camino-al-amanecer")

    os.makedirs(OUT_DIR, exist_ok=True)
    wav_path = os.path.join(OUT_DIR, "_tmp_camino-al-amanecer.wav")
    mp3_path = os.path.join(OUT_DIR, "camino-al-amanecer.mp3")
    opus_path = os.path.join(OUT_DIR, "camino-al-amanecer.opus")

    write_wav(wav_path, stereo, sr=SR)
    export_ffmpeg(wav_path, mp3_path, opus_path=opus_path,
                  aecho="0.6:0.5:80|120:0.25|0.15")
    os.remove(wav_path)
    print("Listo:", mp3_path, opus_path)


if __name__ == "__main__":
    main()
