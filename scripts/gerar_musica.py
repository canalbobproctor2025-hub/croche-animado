"""Gera a trilha própria (livre de direitos) dos reels: public/musica.wav.

Arpejo alegre estilo "ukulele" (síntese Karplus-Strong) em Dó–Sol–Lá menor–Fá, com baixo e chocalho.
Rodar uma vez: python scripts/gerar_musica.py
"""
import wave
from pathlib import Path

import numpy as np

SR = 44100
BPM = 112
DUR = 24.0
rng = np.random.default_rng(7)


def pluck(freq, dur, brilho=0.996):
    n = int(SR * dur)
    p = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, p)
    out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = brilho * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out


def somar(total, s, sinal):
    n = min(len(sinal), len(total) - s)
    if n > 0:
        total[s:s + n] += sinal[:n]


def nota(m):
    return 440.0 * 2 ** ((m - 69) / 12)


ACORDES = [[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]]  # C G Am F
BAIXOS = [36, 43, 45, 41]

total = np.zeros(int(SR * DUR) + SR)
colcheia = 60 / BPM / 2
compasso = colcheia * 8
padrao = [0, 1, 2, 3, 2, 1, 2, 3]
cache = {}

t = 0.0
k = 0
while t < DUR:
    ac = ACORDES[k % 4]
    for j, idx in enumerate(padrao):
        m = ac[idx] + 12
        if m not in cache:
            cache[m] = pluck(nota(m), 0.9)
        s = int((t + j * colcheia) * SR)
        somar(total, s, 0.22 * cache[m])
    b = BAIXOS[k % 4]
    if ("b", b) not in cache:
        cache[("b", b)] = pluck(nota(b), compasso, 0.999)
    for meio in (0, 4):
        s = int((t + meio * colcheia) * SR)
        bb = cache[("b", b)][: int(colcheia * 4 * SR)]
        somar(total, s, 0.35 * bb)
    # chocalho nas colcheias
    for j in range(8):
        s = int((t + j * colcheia) * SR)
        n = int(0.05 * SR)
        env = np.exp(-np.linspace(0, 8, n))
        somar(total, s, (0.05 if j % 2 else 0.03) * rng.uniform(-1, 1, n) * env)
    t += compasso
    k += 1

total = total[: int(SR * DUR)]
total /= np.max(np.abs(total)) * 1.15
pcm = (total * 32767).astype(np.int16)
estereo = np.repeat(pcm[:, None], 2, axis=1)
saida = Path(__file__).resolve().parent.parent / "public" / "musica.wav"
saida.parent.mkdir(exist_ok=True)
with wave.open(str(saida), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(estereo.tobytes())
print("ok", saida)
