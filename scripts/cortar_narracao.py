"""Corta o áudio único do lote em um trecho por roteiro, sem errar.

Uso: python scripts/cortar_narracao.py narracao/lote-AAAA-MM-DD.mp3

Precisa, ao lado do mp3: <lote>.srt (legenda do Dark Planner) e <lote>.ordem.json. Os roteiros vão no
Dark Planner separados por [pause2].
Como funciona:
  1. Acha as pausas longas (≥ 1,2 s) no próprio áudio: tem que dar exatamente (roteiros - 1).
  2. Cada trecho entre pausas é um roteiro. Confere o texto: as palavras da legenda naquele trecho têm que bater
     com o roteiro (≥ 85% e o começo ou o fim iguais). Se algo falhar, para e não grava nada.
  3. Grava public/narracao/<id>.mp3 e anota audio + duracaoAudio no JSON de cada desenho.
"""
import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PADROES = RAIZ / "src" / "padroes"
SAIDA = RAIZ / "public" / "narracao"


def norm(p):
    p = unicodedata.normalize("NFD", p.lower())
    p = "".join(c for c in p if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", p)


def tempo(t):
    h, m, s = t.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def ler_srt(arq):
    palavras = []
    for bloco in re.split(r"\n\s*\n", arq.read_text(encoding="utf-8-sig").strip()):
        linhas = [l for l in bloco.strip().splitlines() if l.strip()]
        idx = next((i for i, l in enumerate(linhas) if "-->" in l), None)
        if idx is None:
            continue
        ini, fim = (tempo(x.strip()) for x in linhas[idx].split("-->"))
        texto = " ".join(linhas[idx + 1:])
        toks = [norm(w) for w in texto.split()]
        toks = [t for t in toks if t]
        for k, t in enumerate(toks):  # vários tokens no mesmo bloco: divide o tempo
            a = ini + (fim - ini) * k / len(toks)
            b = ini + (fim - ini) * (k + 1) / len(toks)
            palavras.append((t, a, b))
    return palavras


def silencios(mp3, minimo):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp3), "-af", f"silencedetect=noise=-38dB:d={minimo}",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(ini, fim))


def duracao(arq):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(arq)], capture_output=True, text=True).stdout)


def falas_de(roteiro, srt, a, b):
    """Legenda na tela: quebra o roteiro em frases curtas (até 30 letras) com o tempo vindo do SRT."""
    trecho = [(w, t0, t1) for w, t0, t1 in srt if a - 0.2 <= (t0 + t1) / 2 <= b + 0.2]
    palavras = [p for p in roteiro.split() if norm(p)]
    tempos = [None] * len(palavras)
    sm = difflib.SequenceMatcher(None, [norm(p) for p in palavras], [w for w, *_ in trecho], autojunk=False)
    for i, j, n in sm.get_matching_blocks():
        for k in range(n):
            tempos[i + k] = trecho[j + k][1] - a
    grupos, atual = [], []
    for i, p in enumerate(palavras):
        if atual and len(" ".join(palavras[k] for k in atual) + " " + p) > 30:
            grupos.append(atual)
            atual = []
        atual.append(i)
        if p[-1] in ".!?:" or (p[-1] == "," and len(" ".join(palavras[k] for k in atual)) > 16):
            grupos.append(atual)
            atual = []
    if atual:
        grupos.append(atual)
    saida = []
    for g in grupos:
        t = next((tempos[k] for k in g if tempos[k] is not None), None)
        if t is None:  # sem tempo próprio: junta com a frase anterior
            t = saida[-1]["a"] + 0.5 if saida else 0.0
        saida.append({"t": " ".join(palavras[k] for k in g), "a": round(max(0.0, t), 2)})
    for n, f in enumerate(saida):
        f["b"] = saida[n + 1]["a"] if n + 1 < len(saida) else round(b - a, 2)
    return saida


def main():
    mp3 = Path(sys.argv[1]).resolve()
    base = mp3.with_suffix("")
    ordem = json.loads(Path(str(base) + ".ordem.json").read_text(encoding="utf-8"))
    roteiros = [json.loads((PADROES / f"{i}.json").read_text(encoding="utf-8"))["roteiro"] for i in ordem]
    total = duracao(mp3)

    # 1) pausas entre roteiros: as do [pause2] (~2 s) são bem mais longas que as da fala (< 1 s)
    pausas = None
    for minimo in (1.2, 1.5, 1.0):
        sil = [(a, b) for a, b in silencios(mp3, minimo) if a > 0.3 and b < total - 0.3]
        if len(sil) == len(ordem) - 1:
            pausas = sil
            break
    if not pausas:
        sys.exit(f"NÃO CORTEI: esperava {len(ordem) - 1} pausas longas e não achei esse número exato.")

    # 2) trechos de fala
    trechos = []
    ini = 0.0
    for a, b in pausas:
        trechos.append((ini, a))
        ini = b
    trechos.append((ini, total))

    # 3) conferência do texto: palavras das legendas que caem em cada trecho x roteiro
    srt = ler_srt(Path(str(base) + ".srt"))
    erros, notas = [], []
    for n, (a, b) in enumerate(trechos):
        falado = [w for w, t0, t1 in srt if a - 0.2 <= (t0 + t1) / 2 <= b + 0.2]
        esperado = [norm(w) for w in roteiros[n].split() if norm(w)]
        nota = difflib.SequenceMatcher(None, esperado, falado, autojunk=False).ratio()
        comeco = esperado[:3] == falado[:3]
        fim = esperado[-3:] == falado[-3:]
        notas.append(nota)
        if nota < 0.85 or not (comeco or fim):
            erros.append(f"{ordem[n]}: texto não confere (semelhança {nota:.0%}, começo {comeco}, fim {fim})")
    if erros:
        sys.exit("NÃO CORTEI. Problemas:\n  " + "\n  ".join(erros))

    # 4) grava os trechos
    SAIDA.mkdir(parents=True, exist_ok=True)
    print(f"{'#':>2} {'desenho':22} {'início':>7} {'dur':>5}  texto")
    for n, id_ in enumerate(ordem):
        a, b = trechos[n]
        a = max(0.0, a - 0.08)
        b = min(total, b + 0.30)
        destino = SAIDA / f"{id_}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", str(mp3),
                        "-af", "afade=t=in:d=0.03,areverse,afade=t=in:d=0.08,areverse",
                        "-ar", "48000", "-ac", "2", "-b:a", "192k", str(destino)], check=True)
        dur = duracao(destino)
        arq = PADROES / f"{id_}.json"
        p = json.loads(arq.read_text(encoding="utf-8"))
        p["audio"] = f"narracao/{id_}.mp3"
        p["duracaoAudio"] = round(dur, 3)
        if p.get("formato"):
            p["falas"] = falas_de(p["roteiro"], srt, a, b)
        arq.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{n + 1:>2} {id_:22} {a:7.2f} {dur:5.2f}  {notas[n]:.0%}")
    print(f"OK: {len(ordem)} trechos em public/narracao/")


if __name__ == "__main__":
    main()
