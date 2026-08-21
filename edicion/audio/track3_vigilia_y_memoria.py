"""
Genera "Vigilia y memoria" -- pista ambiental generativa, reflexiva, solemne
pero serena (para el prologo y los poemas sobre la vejez, la soledad y la
migracion).

Pad grave y lento en modo menor, con mucho espacio (silencios entre
"oleadas" de acorde), mas un drone de fondo de 2-3 osciladores muy graves
con batido lento (leve disonancia que "respira"). Sin percusion ni melodia
marcada.

Salida:
  C:/Poemario_digital/assets/audio/vigilia-y-memoria.mp3
  C:/Poemario_digital/assets/audio/vigilia-y-memoria.opus
"""

import os
import numpy as np

from audio_utils import (
    SR, t_array, sine, pad_layer, normalize_peak, fade_in_out, check_signal,
    write_wav, export_ffmpeg, note_freq, equal_power_pan,
)

DURATION_S = 225.0
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "audio")
OUT_DIR = os.path.normpath(OUT_DIR)

BASE = 110.00  # A2, registro grave

# Acordes de La menor / Mi menor, graves y espaciosos
SWELL_CHORDS = [
    [0, 3, 7],       # Am  (A2 C3 E3)
    [-5, -2, 2],     # Em  (E2 G2 B2)  relativo a A2
    [0, 3, 10],      # Am7-ish (A2 C3 G3)
    [-5, -2, 5],     # Em con 4ta (E2 G2 C3)
]


def build_drone(duration_s, seed):
    """2-3 osciladores muy graves con batido lento (beating)."""
    t = t_array(duration_s, sr=SR)
    rng = np.random.default_rng(seed)

    f1 = 55.00   # A1
    f2 = 55.00 * (2 ** (0.09 / 12.0))   # ligerisimo detune -> batido lento
    f3 = 41.20   # E1
    f3b = 41.20 * (2 ** (-0.07 / 12.0))

    d1 = sine(f1, t, phase=rng.uniform(0, 2 * np.pi))
    d2 = sine(f2, t, phase=rng.uniform(0, 2 * np.pi))
    d3 = sine(f3, t, phase=rng.uniform(0, 2 * np.pi))
    d4 = sine(f3b, t, phase=rng.uniform(0, 2 * np.pi))

    drone = (d1 + d2) * 0.5 + (d3 + d4) * 0.35

    # respiracion muy lenta en amplitud
    breathe = 1.0 + 0.15 * np.sin(2 * np.pi * 0.025 * t + rng.uniform(0, 2 * np.pi))
    drone *= breathe

    peak = np.max(np.abs(drone))
    if peak > 1e-9:
        drone = drone / peak * 0.5

    return drone


def build_swells(duration_s, seed):
    """Oleadas de pad grave separadas por silencios largos."""
    rng = np.random.default_rng(seed)
    n_total = int(duration_s * SR)
    out = np.zeros(n_total)

    t_cursor = 4.0
    chord_i = 0
    while t_cursor < duration_s - 20.0:
        chord = SWELL_CHORDS[chord_i % len(SWELL_CHORDS)]
        chord_i += 1

        swell_dur = rng.uniform(28.0, 42.0)
        attack = rng.uniform(8.0, 12.0)
        release = rng.uniform(10.0, 15.0)
        gap_after = rng.uniform(10.0, 20.0)

        seg_dur = min(swell_dur, duration_s - t_cursor)
        if seg_dur < 10:
            break

        freqs = [note_freq(BASE, s) for s in chord]
        freqs += [note_freq(BASE, s + 12) for s in chord]

        layer = pad_layer(freqs, seg_dur, sr=SR, detune_cents=5.0, layers=3,
                           lfo_rate=rng.uniform(0.03, 0.06), lfo_depth=0.1,
                           seed=rng.integers(0, 1_000_000))

        n_seg = len(layer)
        n_att = min(int(attack * SR), n_seg // 2)
        n_rel = min(int(release * SR), n_seg - n_att)
        n_sus = n_seg - n_att - n_rel

        att = 0.5 * (1 - np.cos(np.linspace(0, np.pi, max(n_att, 1))))
        rel = 0.5 * (1 + np.cos(np.linspace(0, np.pi, max(n_rel, 1))))
        window = np.concatenate([att, np.ones(max(n_sus, 0)), rel])[:n_seg]
        layer *= window
        layer *= rng.uniform(0.55, 0.85)

        idx0 = int(t_cursor * SR)
        idx1 = idx0 + n_seg
        if idx1 > n_total:
            layer = layer[: n_total - idx0]
            idx1 = n_total
        out[idx0:idx1] += layer

        t_cursor += seg_dur + gap_after

    return out


def main():
    print("Generando 'Vigilia y memoria'...")

    drone_L = build_drone(DURATION_S, seed=41)
    drone_R = build_drone(DURATION_S, seed=42)

    swells_L = build_swells(DURATION_S, seed=51)
    swells_R = build_swells(DURATION_S, seed=52)

    left = drone_L * 0.55 + swells_L * 0.8
    right = drone_R * 0.55 + swells_R * 0.8

    stereo = np.stack([left, right], axis=1)
    stereo = normalize_peak(stereo, target_db=-3.0)
    stereo = fade_in_out(stereo, sr=SR, fade_in_s=3.0, fade_out_s=3.0)

    check_signal(stereo.reshape(-1), "vigilia-y-memoria")

    os.makedirs(OUT_DIR, exist_ok=True)
    wav_path = os.path.join(OUT_DIR, "_tmp_vigilia-y-memoria.wav")
    mp3_path = os.path.join(OUT_DIR, "vigilia-y-memoria.mp3")
    opus_path = os.path.join(OUT_DIR, "vigilia-y-memoria.opus")

    write_wav(wav_path, stereo, sr=SR)
    export_ffmpeg(wav_path, mp3_path, opus_path=opus_path,
                  aecho="0.65:0.55:100|150:0.28|0.18")
    os.remove(wav_path)
    print("Listo:", mp3_path, opus_path)


if __name__ == "__main__":
    main()
