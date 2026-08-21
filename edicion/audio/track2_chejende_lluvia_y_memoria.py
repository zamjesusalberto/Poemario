"""
Genera "Chejende, lluvia y memoria" -- pista ambiental generativa, nostalgica
y hogarena (Chejende: pueblo natal del autor en Venezuela).

Textura de lluvia suave: ruido rosa filtrado con pasabajos + modulacion lenta
de intensidad + gotas individuales (transitorios cortos filtrados). Debajo,
un pad calido y muy tenue en La menor natural / re dorico, sin percusion.

Salida:
  C:/Poemario_digital/assets/audio/chejende-lluvia-y-memoria.mp3
  C:/Poemario_digital/assets/audio/chejende-lluvia-y-memoria.opus
"""

import os
import numpy as np

from audio_utils import (
    SR, t_array, pink_noise, fft_lowpass, fft_bandpass, smooth_random_curve,
    pad_layer, normalize_peak, fade_in_out, check_signal, write_wav,
    export_ffmpeg, note_freq,
)

DURATION_S = 220.0
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "audio")
OUT_DIR = os.path.normpath(OUT_DIR)

BASE = 220.00  # A3

# Progresion lenta en La menor natural / Re dorico: Am - F - Am - G(sus)
CHORDS = [
    [0, 3, 7],      # Am  (A C E)
    [-2, 1, 5],     # G   (G B D)  (relativo a A3: -2 semitonos = G3)
    [0, 3, 7],       # Am
    [-4, 0, 5],      # F (F A C) relativo: -4 = F3
]


def build_rain(duration_s, seed):
    n = int(duration_s * SR)
    rng = np.random.default_rng(seed)

    raw = pink_noise(n, sr=SR, seed=seed)
    filtered = fft_lowpass(raw, cutoff_hz=3200, sr=SR, steepness=4)
    filtered = fft_lowpass(filtered, cutoff_hz=3200, sr=SR, steepness=4)

    # modulacion lenta de intensidad (rachas de lluvia mas o menos intensa)
    intensity = smooth_random_curve(n, sr=SR, rate_hz=0.06, seed=seed + 1,
                                     lo=0.55, hi=1.0)
    body = filtered * intensity

    peak = np.max(np.abs(body))
    if peak > 1e-9:
        body = body / peak * 0.5

    return body


def build_droplets(duration_s, seed):
    rng = np.random.default_rng(seed)
    n_total = int(duration_s * SR)
    out = np.zeros(n_total)

    t_cursor = 1.0
    while t_cursor < duration_s - 1.0:
        t_cursor += rng.uniform(0.25, 0.9)
        if t_cursor >= duration_s - 1.0:
            break
        dur = rng.uniform(0.04, 0.09)
        n_drop = int(dur * SR)
        drop = rng.standard_normal(n_drop)
        drop = fft_bandpass(drop, low_hz=1500, high_hz=6000, sr=SR, steepness=3)
        env = np.exp(-np.linspace(0, 10, n_drop))
        drop *= env
        peak = np.max(np.abs(drop))
        if peak > 1e-9:
            drop = drop / peak * rng.uniform(0.08, 0.22)

        idx0 = int(t_cursor * SR)
        idx1 = idx0 + n_drop
        if idx1 > n_total:
            drop = drop[: n_total - idx0]
            idx1 = n_total
        out[idx0:idx1] += drop

    return out


def build_pad(duration_s, seed):
    n_chords = len(CHORDS)
    block_len = duration_s / n_chords
    crossfade = 10.0

    n_total = int(duration_s * SR)
    out = np.zeros(n_total)
    rng = np.random.default_rng(seed)

    for i, chord in enumerate(CHORDS):
        start = i * block_len
        end = start + block_len
        seg_start = max(0.0, start - (crossfade / 2 if i > 0 else 0.0))
        seg_end = min(duration_s, end + (crossfade / 2 if i < n_chords - 1 else 0.0))
        seg_dur = seg_end - seg_start

        freqs = [note_freq(BASE, s - 12) for s in chord]
        freqs += [note_freq(BASE, s) for s in chord]

        layer = pad_layer(freqs, seg_dur, sr=SR, detune_cents=6.0, layers=3,
                           lfo_rate=rng.uniform(0.04, 0.08), lfo_depth=0.07,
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


def main():
    print("Generando 'Chejende, lluvia y memoria'...")

    rain_L = build_rain(DURATION_S, seed=11)
    rain_R = build_rain(DURATION_S, seed=12)

    drops_L = build_droplets(DURATION_S, seed=21)
    drops_R = build_droplets(DURATION_S, seed=22)

    pad_L = build_pad(DURATION_S, seed=31)
    pad_R = build_pad(DURATION_S, seed=32)

    # el pad va muy tenue, la lluvia domina la textura
    left = rain_L * 0.7 + drops_L * 0.6 + pad_L * 0.28
    right = rain_R * 0.7 + drops_R * 0.6 + pad_R * 0.28

    stereo = np.stack([left, right], axis=1)
    stereo = normalize_peak(stereo, target_db=-3.0)
    stereo = fade_in_out(stereo, sr=SR, fade_in_s=3.0, fade_out_s=3.0)

    check_signal(stereo.reshape(-1), "chejende-lluvia-y-memoria")

    os.makedirs(OUT_DIR, exist_ok=True)
    wav_path = os.path.join(OUT_DIR, "_tmp_chejende-lluvia-y-memoria.wav")
    mp3_path = os.path.join(OUT_DIR, "chejende-lluvia-y-memoria.mp3")
    opus_path = os.path.join(OUT_DIR, "chejende-lluvia-y-memoria.opus")

    write_wav(wav_path, stereo, sr=SR)
    export_ffmpeg(wav_path, mp3_path, opus_path=opus_path,
                  aecho="0.55:0.4:60|90:0.2|0.12")
    os.remove(wav_path)
    print("Listo:", mp3_path, opus_path)


if __name__ == "__main__":
    main()
