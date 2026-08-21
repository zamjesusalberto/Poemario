"""
audio_utils.py
Utilidades de sintesis generativa para el poemario digital de Ramon Lopez.

Solo numpy + wave (stdlib) para sintesis. ffmpeg (via subprocess) se usa
unicamente para el post-proceso final: reverb/eco (aecho), limitador y
exportacion a mp3/opus.

No usa muestras, samples ni librerias externas de audio: todo el sonido
se genera matematicamente (osciladores, ruido filtrado en el dominio de
la frecuencia, envolventes).
"""

import numpy as np
import wave
import subprocess

SR = 44100


# ---------------------------------------------------------------------------
# Utilidades basicas
# ---------------------------------------------------------------------------

def t_array(duration_s, sr=SR):
    return np.arange(int(duration_s * sr)) / sr


def sine(freq, t, phase=0.0):
    return np.sin(2 * np.pi * freq * t + phase)


def semitone_ratio(semitones):
    return 2.0 ** (semitones / 12.0)


def note_freq(base_freq, semitones):
    return base_freq * semitone_ratio(semitones)


# ---------------------------------------------------------------------------
# Filtros en el dominio de la frecuencia (sustituto de scipy.signal)
# ---------------------------------------------------------------------------

def fft_lowpass(x, cutoff_hz, sr=SR, steepness=6):
    n = len(x)
    X = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(n, d=1.0 / sr)
    mask = 1.0 / np.sqrt(1.0 + (freqs / max(cutoff_hz, 1e-6)) ** (2 * steepness))
    X *= mask
    return np.fft.irfft(X, n)


def fft_highpass(x, cutoff_hz, sr=SR, steepness=6):
    n = len(x)
    X = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(n, d=1.0 / sr)
    freqs_safe = np.maximum(freqs, 1e-6)
    mask = 1.0 / np.sqrt(1.0 + (max(cutoff_hz, 1e-6) / freqs_safe) ** (2 * steepness))
    X *= mask
    return np.fft.irfft(X, n)


def fft_bandpass(x, low_hz, high_hz, sr=SR, steepness=6):
    x = fft_highpass(x, low_hz, sr=sr, steepness=steepness)
    x = fft_lowpass(x, high_hz, sr=sr, steepness=steepness)
    return x


# ---------------------------------------------------------------------------
# Ruido
# ---------------------------------------------------------------------------

def pink_noise(n_samples, sr=SR, seed=None):
    """Ruido rosa (1/f) generado por filtrado espectral de ruido blanco."""
    rng = np.random.default_rng(seed)
    white = rng.standard_normal(n_samples)
    X = np.fft.rfft(white)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / sr)
    freqs[0] = freqs[1] if len(freqs) > 1 else 1.0
    scale = 1.0 / np.sqrt(freqs)
    X *= scale
    pink = np.fft.irfft(X, n_samples)
    peak = np.max(np.abs(pink))
    if peak > 1e-9:
        pink = pink / peak
    return pink


def smooth_random_curve(n_samples, sr=SR, rate_hz=0.2, seed=None, lo=0.0, hi=1.0):
    """Curva aleatoria suave (para modular intensidad de lluvia, respiracion, etc.)"""
    rng = np.random.default_rng(seed)
    noise = rng.standard_normal(n_samples)
    smooth = fft_lowpass(noise, rate_hz, sr=sr, steepness=2)
    smooth -= smooth.min()
    mx = smooth.max()
    if mx > 1e-9:
        smooth /= mx
    return lo + smooth * (hi - lo)


# ---------------------------------------------------------------------------
# Envolventes / pads / punteos
# ---------------------------------------------------------------------------

def raised_cosine_window(n_attack, n_sustain, n_release):
    att = 0.5 * (1 - np.cos(np.linspace(0, np.pi, max(n_attack, 1))))
    sus = np.ones(max(n_sustain, 0))
    rel = 0.5 * (1 + np.cos(np.linspace(0, np.pi, max(n_release, 1))))
    return np.concatenate([att, sus, rel])


def exp_pluck_env(n_samples, sr=SR, attack_s=0.006, decay_rate=2.5):
    t = np.arange(n_samples) / sr
    env = np.exp(-decay_rate * t)
    a_n = max(1, int(attack_s * sr))
    a_n = min(a_n, n_samples)
    env[:a_n] *= np.linspace(0, 1, a_n)
    return env


def pluck_tone(freq, duration_s, sr=SR, decay_rate=2.2, brightness=0.22, seed=None):
    """Timbre tipo kalimba/mbira: fundamental + armonicos suaves + decaimiento exponencial."""
    t = t_array(duration_s, sr)
    n = len(t)
    env = exp_pluck_env(n, sr, decay_rate=decay_rate)
    rng = np.random.default_rng(seed)
    detune = rng.uniform(-0.3, 0.3)
    f = freq * (2.0 ** (detune / 1200.0))
    tone = sine(f, t)
    tone += brightness * 0.6 * sine(f * 2.0, t)
    tone += brightness * 0.25 * sine(f * 3.005, t)
    tone += 0.05 * rng.standard_normal(n) * np.exp(-40 * t)  # click de ataque
    return tone * env


def pad_layer(freqs, duration_s, sr=SR, detune_cents=6.0, layers=3,
              lfo_rate=0.07, lfo_depth=0.08, seed=None):
    """Pad de sintetizador: varias capas de senos ligeramente desafinadas por nota,
    con un LFO lento de amplitud para que 'respire'."""
    t = t_array(duration_s, sr)
    n = len(t)
    out = np.zeros(n)
    rng = np.random.default_rng(seed)
    for f in freqs:
        for _ in range(layers):
            cents = rng.uniform(-1, 1) * detune_cents
            fL = f * (2.0 ** (cents / 1200.0))
            phase = rng.uniform(0, 2 * np.pi)
            out += sine(fL, t, phase)
    out /= max(1, (len(freqs) * layers))
    lfo_phase = rng.uniform(0, 2 * np.pi)
    lfo = 1.0 + lfo_depth * np.sin(2 * np.pi * lfo_rate * t + lfo_phase)
    out *= lfo
    return out


# ---------------------------------------------------------------------------
# Mezcla / master
# ---------------------------------------------------------------------------

def normalize_peak(x, target_db=-3.0):
    peak = np.max(np.abs(x))
    if peak < 1e-9:
        return x
    target = 10 ** (target_db / 20.0)
    return x * (target / peak)


def fade_in_out(x, sr=SR, fade_in_s=3.0, fade_out_s=3.0):
    """Aplica fade-in/out con curva de coseno. Al desvanecer a silencio en ambos
    extremos, el bucle queda 'sin costura' perceptible (silencio-a-silencio)."""
    x = x.copy()
    n_in = int(fade_in_s * sr)
    n_out = int(fade_out_s * sr)
    fin = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n_in)))
    fout = 0.5 * (1 + np.cos(np.linspace(0, np.pi, n_out)))
    if x.ndim == 1:
        x[:n_in] *= fin
        x[-n_out:] *= fout
    else:
        x[:n_in, :] *= fin[:, None]
        x[-n_out:, :] *= fout[:, None]
    return x


def check_signal(x, name=""):
    if np.any(~np.isfinite(x)):
        raise ValueError(f"{name}: contiene NaN/Inf -- abortando exportacion")
    peak = np.max(np.abs(x))
    db = 20 * np.log10(peak + 1e-12)
    print(f"[check] {name}: peak={peak:.4f} ({db:.2f} dBFS), muestras={len(x)}")
    if peak > 1.0:
        raise ValueError(f"{name}: pico fuera de rango [-1,1] ({peak})")
    return peak


def write_wav(path, stereo_float, sr=SR):
    stereo_float = np.clip(stereo_float, -1.0, 1.0)
    ints = (stereo_float * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(np.ascontiguousarray(ints).tobytes())


def export_ffmpeg(wav_path, mp3_path, opus_path=None,
                   aecho="0.6:0.5:80|120:0.25|0.15",
                   mp3_bitrate="128k", opus_bitrate="96k"):
    """Aplica reverb/eco suave (aecho), limita picos y exporta a mp3 (y opcionalmente opus)."""
    af = f"aecho={aecho},alimiter=limit=0.97:attack=5:release=50"

    cmd_mp3 = [
        "ffmpeg", "-y", "-i", wav_path,
        "-af", af,
        "-ar", "44100",
        "-codec:a", "libmp3lame", "-b:a", mp3_bitrate,
        mp3_path,
    ]
    r = subprocess.run(cmd_mp3, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg (mp3) fallo:\n{r.stderr}")

    if opus_path:
        cmd_opus = [
            "ffmpeg", "-y", "-i", wav_path,
            "-af", af,
            "-ar", "48000",
            "-codec:a", "libopus", "-b:a", opus_bitrate,
            opus_path,
        ]
        r2 = subprocess.run(cmd_opus, capture_output=True, text=True)
        if r2.returncode != 0:
            raise RuntimeError(f"ffmpeg (opus) fallo:\n{r2.stderr}")


def equal_power_pan(mono, pan):
    """pan en [-1, 1]: -1 = izquierda, 0 = centro, 1 = derecha."""
    angle = (pan + 1.0) * (np.pi / 4.0)  # 0..pi/2
    gainL = np.cos(angle)
    gainR = np.sin(angle)
    left = mono * gainL
    right = mono * gainR
    return left, right
