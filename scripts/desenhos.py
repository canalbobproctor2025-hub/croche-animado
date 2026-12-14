"""Gera os desenhos (gráficos) do lote: src/padroes/<id>.json + src/padroes/index.ts + prévia em out/previa.png.

Uso: python scripts/desenhos.py
Cada desenho tem um roteiro de narração com marcadores {L} (largura), {A} (altura) e {N} (número de cores),
preenchidos automaticamente a partir do gráfico final, para o texto nunca errar o tamanho.
"""
import json
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PADROES = RAIZ / "src" / "padroes"

COR = {
    "K": ("Roxo escuro", "#3B1F4A"),
    "W": ("Branco", "#FFFFFF"),
    "R": ("Rosa choque", "#FF2E93"),
    "N": ("Rosa claro", "#FF9BD0"),
    "V": ("Vermelho", "#F0263C"),
    "O": ("Laranja", "#FF7A00"),
    "Y": ("Amarelo", "#FFC400"),
    "L": ("Verde-limão", "#8BE13A"),
    "G": ("Verde", "#00B85C"),
    "T": ("Turquesa", "#00C2B2"),
    "C": ("Azul-céu", "#3ED3FF"),
    "B": ("Azul", "#2F6BFF"),
    "P": ("Roxo", "#8A3FFC"),
    "M": ("Marrom", "#9A5B32"),
    "S": ("Pêssego", "#FFC6A5"),
    "X": ("Cinza", "#A7A7B8"),
}
FUNDOS = {
    "creme": ("Creme", "#FFF1DC"),
    "azulzinho": ("Azul bebê", "#DDF3FF"),
    "amarelinho": ("Amarelo bebê", "#FFF4B8"),
    "verdinho": ("Verde bebê", "#E2FBD7"),
    "lilas": ("Lilás", "#EBDDFF"),
    "rosinha": ("Rosa bebê", "#FFE0F0"),
    "verdao": ("Verde", "#1FA463"),
}
GRADIENTES = [
    ["#FF2E93", "#FF7A00", "#FFC400"],
    ["#7B2FF7", "#FF2E93", "#FF7A00"],
    ["#00C2B2", "#2F6BFF", "#8A3FFC"],
    ["#00B85C", "#8BE13A", "#FFC400"],
    ["#FF7A00", "#F0263C", "#FF2E93"],
    ["#2F6BFF", "#3ED3FF", "#00C2B2"],
    ["#8A3FFC", "#FF2E93", "#FF9BD0"],
]

# ------------------------------------------------------------------ desenhos à mão
# (id, título, capa, fundo, arte, roteiro)
ICONES = [
    ("arvore-natal", "Árvore de Natal de Crochê", "Árvore de Natal", "creme", """
......Y......
.....YYY.....
......G......
.....GGG.....
....GGRGG....
...GGGGGGG...
....GGGGY....
...GGBGGGG...
..GGGGGGGRG..
...GGGGGGG...
..GYGGGGBGG..
.GGGGGRGGGGG.
GGGGGGGGGGGGG
.....MMM.....
.....MMM.....
""", "O Natal tá chegando e essa árvore de crochê vai deixar sua casa toda enfeitada! São {L} pontos de largura por {A} carreiras, com {N} cores. Comece pela carreira de baixo e acompanhe a agulha. Salva pra fazer antes do Natal!"),
    ("boneco-neve", "Boneco de Neve de Crochê", "Boneco de Neve", "azulzinho", """
....KKKKK....
....KKKKK....
...KKKKKKK...
...XWWWWWX...
..XWWKWKWWX..
..XWWWOOWWX..
..XWKWWWKWX..
...XWKKKWX...
..VVVVVVVVV..
.XWWWWVVWWWX.
XWWWWWKVWWWWX
XWWWWWWWWWWWX
XWWWWWKWWWWWX
.XWWWWWWWWWX.
..XXXXXXXXX..
""", "Olha que fofura esse boneco de neve de crochê, com cachecol vermelho e tudo! O gráfico tem {L} pontos de largura e {A} carreiras. Vai ponto a ponto, sem pressa, que fica lindo. Salva esse vídeo e manda pra quem ama Natal!"),
    ("presente", "Presente de Natal de Crochê", "Presente", "rosinha", """
...RR...RR...
..R..R.R..R..
...RRRRRRR...
VVVVVVRVVVVVV
VVVVVVRVVVVVV
RRRRRRRRRRRRR
.VVVVVRVVVVV.
.VVVVVRVVVVV.
.VVVVVRVVVVV.
.VVVVVRVVVVV.
.VVVVVRVVVVV.
.VVVVVRVVVVV.
.VVVVVRVVVVV.
""", "Que tal um presentinho de crochê pra decorar o Natal? Esse gráfico tem {L} pontos por {A} carreiras e só {N} cores. Fica perfeito em almofada, tapete ou chaveiro. Salva pra fazer depois e me conta qual cor você vai usar!"),
    ("bengala-doce", "Bengala Doce de Crochê", "Bengala Doce", "verdao", """
...WWVVWW...
..VVWWVVWWV.
.WW......VV.
.VV......WW.
.........VV.
.........WW.
.........VV.
.........WW.
.........VV.
.........WW.
.........VV.
.........WW.
.........VV.
""", "A bengala doce é o docinho mais fofo do Natal, e em crochê fica ainda melhor! São {L} pontos de largura e {A} carreiras, alternando vermelho e branco. Segue a agulha carreira por carreira. Salva pra fazer depois!"),
    ("estrela", "Estrela de Crochê", "Estrela", "lilas", """
......K......
.....KYK.....
.....KYK.....
....KYYYK....
KKKKKYYYKKKKK
KYYYYYYYYYYYK
.KYYYYYYYYYK.
..KYYYYYYYK..
..KYYYYYYYK..
.KYYYYKYYYYK.
.KYYKK.KKYYK.
KYKK.....KKYK
KK.........KK
""", "Essa estrela de crochê brilha em qualquer lugar: na árvore, no quarto ou na bolsa! O gráfico tem {L} pontos de largura por {A} carreiras. Comece por baixo e siga cada ponto com calma. Salva esse vídeo pra não perder!"),
    ("gatinho", "Gatinho de Crochê", "Gatinho", "azulzinho", """
.K...........K.
.KK.........KK.
.KOK.......KOK.
.KOOKKKKKKKOOK.
.KOOOOOOOOOOOK.
KOOOOOOOOOOOOOK
KOOKKOOOOOKKOOK
KOOKWOOOOOKWOOK
KOOOOOONOOOOOOK
KNNOOOKKKOOONNK
.KOOOOOKOOOOOK.
..KOOOOOOOOOK..
...KKKKKKKKK...
""", "Quem aí ama gatinho? Esse gatinho laranja de crochê é a coisa mais fofa! São {L} pontos de largura e {A} carreiras, com {N} cores. Acompanha a agulha ponto a ponto. Salva e marca aquela amiga que é louca por gatos!"),
    ("sorvete", "Sorvete de Crochê", "Sorvete", "amarelinho", """
....KKKKK....
..KKNNNNNKK..
.KNNWNNNNNNK.
.KNWNNNRNNNK.
KNNNNNNNNNNNK
KRNNNRNNNNRNK
.KKKKKKKKKKK.
..KOOYOOYOK..
..KOYOOYOOK..
...KOOYOOK...
...KOYOOYK...
....KOOYK....
....KYOOK....
.....KOK.....
......K......
""", "Um sorvete de morango que nunca derrete! Esse gráfico de crochê tem {L} pontos por {A} carreiras e cores bem docinhas. Comece pela casquinha, lá embaixo, e vai subindo. Salva pra fazer no fim de semana!"),
    ("cupcake", "Cupcake de Crochê", "Cupcake", "rosinha", """
......V......
.....KVK.....
...KKNNNKK...
..KNNNWNNNK..
.KNNWNNNNNNK.
.KNNNNNNWNNK.
KNNNWNNNNNNNK
KKKKKKKKKKKKK
.KCCWCCWCCWK.
.KCCWCCWCCWK.
..KCWCCWCCK..
..KCWCCWCCK..
...KKKKKKK...
""", "Olha esse cupcake de crochê com cerejinha em cima! São {L} pontos de largura e {A} carreiras, com {N} cores bem alegres. Siga a agulha carreira por carreira e pronto. Salva esse vídeo pra fazer depois!"),
    ("melancia", "Fatia de Melancia de Crochê", "Melancia", "creme", """
VVVVVVVVVVVVVVV
.VVVKVVVVVKVVV.
.VVVVVVKVVVVVV.
..VVKVVVVVKVV..
..VVVVVVVVVVV..
...VVVVKVVVV...
....VVVVVVV....
....WWWWWWW....
.....GGGGG.....
......GGG......
""", "Bateu calor? Essa fatia de melancia de crochê é puro verão! O gráfico tem {L} pontos de largura por {A} carreiras, com sementinhas e tudo. Começa pela casca verde, lá embaixo. Salva pra fazer depois!"),
    ("morango", "Morango de Crochê", "Morango", "verdinho", """
....G...G....
...GGGGGGG...
..GGGGGGGGG..
.KVVGGGGGVVK.
KVVYVVVVYVVVK
KVVVVVYVVVYVK
KVYVVVVVVVVVK
.KVVVYVVVYVK.
.KVVVVVVVVVK.
..KVVYVVVVK..
...KVVVYVK...
....KVVVK....
.....KKK.....
""", "Esse morango de crochê é lindo demais pra comer! São {L} pontos de largura e {A} carreiras. Os pontinhos amarelos são as sementes, então capricha nelas. Segue a agulha e salva esse vídeo pra não perder!"),
    ("maca", "Maçã de Crochê", "Maçã", "amarelinho", """
......M......
......MGG....
.....MGGGG...
..KKKMKKKK...
.KVVVVVVVVK..
KVVWVVVVVVVK.
KVWVVVVVVVVK.
KVVVVVVVVVVK.
KVVVVVVVVVVK.
.KVVVVVVVVK..
.KVVVVVVVVK..
..KVVKKVVK...
...KK..KK....
""", "Uma maçã vermelhinha pra presentear a professora ou enfeitar a cozinha! O gráfico tem {L} pontos por {A} carreiras e só {N} cores. Começa por baixo e acompanha a agulha. Salva pra fazer depois!"),
    ("cereja", "Cerejas de Crochê", "Cerejas", "lilas", """
.........GG....
........GGGG...
.......M.......
......M.M......
.....M...M.....
....M.....M....
...M.......M...
..KMK.....KMK..
.KVVVK...KVVVK.
KVWVVVK.KVWVVVK
KVVVVVK.KVVVVVK
KVVVVVK.KVVVVVK
.KVVVK...KVVVK.
..KKK.....KKK..
""", "Duas cerejinhas de crochê, perfeitas pra aplicar em bolsa, camiseta ou tapete! São {L} pontos de largura e {A} carreiras. Vai com calma no cabinho marrom. Salva esse vídeo e manda pra amiga do crochê!"),
    ("sol", "Sol Sorridente de Crochê", "Sol", "azulzinho", """
......Y......
..Y...Y...Y..
...Y.....Y...
.....YYY.....
....YYYYY....
YY.YYYYYYY.YY
...YYKYKYY...
....YYYYY....
...YNYYYNY...
...YYKKKYY...
.....YYY.....
...Y.....Y...
..Y...Y...Y..
......Y......
""", "Um solzinho sorridente pra deixar o dia mais feliz! Esse gráfico de crochê tem {L} pontos por {A} carreiras, com bochechinhas rosadas. Começa pelos raios de baixo e sobe. Salva pra fazer depois!"),
    ("lua", "Lua e Estrelas de Crochê", "Lua", "lilas", """
.....YYYY.....
...YYYYY......
..YYYYY.....Y.
.YYYYY.....YYY
.YYYY.......Y.
YYYYY.........
YYYYY.....Y...
YYYYY.........
YYYYYY........
.YYYYYY.....Y.
.YYYYYYYY..YYY
..YYYYYYYYYYY.
...YYYYYYYY...
.....YYYY.....
""", "Lua e estrelinhas de crochê, perfeitas pra manta de bebê! O gráfico tem {L} pontos de largura e {A} carreiras. Comece pela carreira de baixo e siga a agulha. Salva esse vídeo pra fazer na hora de dormir!"),
    ("arco-iris", "Arco-íris de Crochê", "Arco-íris", "azulzinho", """
....VVVVVVV....
..VVOOOOOOOVV..
.VOOYYYYYYYOOV.
.VOYYGGGGGYYOV.
VOYGGBBBBBGGYOV
VOYGBBPPPBBGYOV
VOYGBP...PBGYOV
VOYGBP...PBGYOV
WWWWW.....WWWWW
WWWWWW...WWWWWW
.WWWW.....WWWW.
""", "Um arco-íris de crochê com nuvenzinhas, cheio de cor! São {L} pontos de largura por {A} carreiras, com {N} cores. Segue a ordem das cores e não tem erro. Salva pra fazer depois e marca quem ama colorido!"),
    ("borboleta", "Borboleta de Crochê", "Borboleta", "verdinho", """
.K.........K.
..K.......K..
RRR.K...K.RRR
RNNR.KKK.RNNR
RNYNR.K.RNYNR
RNNNRRKRRNNNR
.RNNNRKRNNNR.
..RRRRKRRRR..
..PPPRKRPPP..
.PNNPRKRPNNP.
.PNNP.K.PNNP.
..PP..K..PP..
""", "Essa borboleta de crochê é uma explosão de cor! O gráfico tem {L} pontos por {A} carreiras, com asas rosa e roxas. Faz ponto a ponto, acompanhando a agulha. Salva esse vídeo pra não perder!"),
    ("coruja", "Coruja de Crochê", "Coruja", "creme", """
.KK.......KK.
.KMK.....KMK.
.KMMKKKKKMMK.
KMWWWMMMWWWMK
KWWKKWMWKKWWK
KWWKKWOWKKWWK
KMWWWMOMWWWMK
KMMMMMMMMMMMK
KMMSSSSSSSMMK
KMSSMSSMSSSMK
KMSSSSSSSSSMK
.KMSSMSSMSMK.
..KMMMMMMMK..
...OO...OO...
""", "Que olhar fofo tem essa corujinha de crochê! São {L} pontos de largura e {A} carreiras, com {N} cores. Capricha nos olhos, que são o charme dela. Salva pra fazer depois e manda pra quem coleciona corujas!"),
    ("peixinho", "Peixinho de Crochê", "Peixinho", "azulzinho", """
.....KKKK.......
...KKOOOOKK..KK.
..KOOOOYOOOK.KOK
.KOWKOOOYOOOKOOK
KOOKKOOOOYOOOOOK
KOOOOOOOOYOOOOOK
.KOOOOOOYOOOKOOK
..KOOOOOYOOK.KOK
...KKOOOOKK..KK.
.....KKKK.......
""", "Um peixinho laranja nadando no seu crochê! Esse gráfico tem {L} pontos de largura por {A} carreiras, fácil de fazer. Comece embaixo e vai seguindo a agulha. Salva esse vídeo pra fazer depois!"),
    ("pinguim", "Pinguim de Crochê", "Pinguim", "azulzinho", """
....KKKKK....
...KKKKKKK...
..KKWWKWWKK..
..KWKWWWKWK..
..KWWWOWWWK..
.KKWWOOOWWKK.
KKKWWWWWWWKKK
KKWWWWWWWWWKK
.KWWWWWWWWWK.
.KWWWWWWWWWK.
..KWWWWWWWK..
...KKKKKKK...
...OOO.OOO...
""", "Esse pinguim de crochê é fofo demais! O gráfico tem {L} pontos por {A} carreiras e quase todo em preto e branco, bem fácil. Capricha nos pezinhos laranja. Salva pra fazer depois!"),
    ("ursinho", "Ursinho de Crochê", "Ursinho", "rosinha", """
.KKK.....KKK.
KMSMK...KMSMK
KMSMKKKKKMSMK
.KMMMMMMMMMK.
.KMMMMMMMMMK.
KMMKMMMMMKMMK
KMMMMMMMMMMMK
KMMMSSSSSMMMK
KMMSSSKSSSMMK
KMMSSKKKSSMMK
.KMMSSSSSMMK.
..KKMMMMMKK..
....KKKKK....
""", "O ursinho de crochê é clássico e todo mundo ama! São {L} pontos de largura e {A} carreiras, com {N} cores. Vai ponto a ponto e o rostinho aparece no final. Salva esse vídeo e manda pra quem vai ganhar bebê!"),
    ("cacto", "Cacto de Crochê", "Cacto", "amarelinho", """
.....GGG.....
....GGLGG....
....GLGGG....
.G..GGGLG....
GGG.GLGGG..G.
GLG.GGGLG.GGG
GGGGGLGGG.GLG
.GGGGGGLGGGGG
....GLGGGGGG.
....GGGLG....
..OOOOOOOOO..
..OYOOYOOYO..
...OOOOOOO...
...OOOOOOO...
""", "Um cacto de crochê que não precisa regar! Esse gráfico tem {L} pontos por {A} carreiras, com vasinho laranja. Comece pelo vaso e vai subindo. Salva pra fazer depois e decorar sua mesa!"),
    ("casinha", "Casinha de Crochê", "Casinha", "verdinho", """
......V......
.....VVV.....
....VVVVV....
...VVVVVVV...
..VVVVVVVVV..
.VVVVVVVVVVV.
VVVVVVVVVVVVV
.YYYYYYYYYYY.
.YCCYYYYYCCY.
.YCCYYMYYCCY.
.YYYYYMMYYYY.
.YYYYYMMYYYY.
GGGGGGMMGGGGG
""", "Lar doce lar em crochê! Essa casinha tem {L} pontos de largura e {A} carreiras, com janelinhas azuis e porta marrom. Segue a agulha carreira por carreira. Salva esse vídeo pra fazer depois!"),
    ("diamante", "Diamante de Crochê", "Diamante", "lilas", """
...KKKKKKK...
..KCWCCCWCK..
.KCWCCCCCWCK.
KKKKKKKKKKKKK
KCCBCCWCCBCCK
.KCCBCCCBCCK.
..KCCBCBCCK..
...KCCBCCK...
....KCCCK....
.....KCK.....
......K......
""", "Um diamante de crochê pra quem é preciosa! O gráfico tem {L} pontos por {A} carreiras, em tons de azul. Comece pela pontinha de baixo e vai abrindo. Salva esse vídeo e marca uma amiga diamante!"),
    ("coroa", "Coroa de Crochê", "Coroa", "rosinha", """
Y.....Y.....Y
YY...YYY...YY
YYY.YYYYY.YYY
YYYYYYYYYYYYY
YYYYYYYYYYYYY
YYRYYYBYYYRYY
YYYYYYYYYYYYY
OOOOOOOOOOOOO
""", "Uma coroa de crochê pra rainha da casa! São {L} pontos de largura e só {A} carreiras, rapidinho de fazer. Use amarelo bem vivo e pedrinhas coloridas. Salva pra fazer depois!"),
]

# ------------------------------------------------------------------ letras
FONTE = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#..##", "#...#", "#...#", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
}
LETRA_CORES = {"A": "R", "B": "B", "C": "T", "D": "P", "F": "O", "G": "G",
               "J": "V", "L": "P", "M": "R", "P": "B", "R": "O", "S": "T"}
LETRA_BORDA = {"A": "Y", "B": "R", "C": "O", "D": "Y", "F": "R", "G": "Y",
               "J": "Y", "L": "N", "M": "C", "P": "Y", "R": "P", "S": "R"}


def letra(ch):
    cor, borda = LETRA_CORES[ch], LETRA_BORDA[ch]
    miolo = []
    for linha in FONTE[ch]:
        lin = "".join(cor * 2 if c == "#" else ".." for c in linha)
        miolo += [lin, lin]
    w = len(miolo[0]) + 4
    linhas = [borda * w, borda + "." * (w - 2) + borda]
    linhas += [borda + "." + m + "." + borda for m in miolo]
    linhas += [borda + "." * (w - 2) + borda, borda * w]
    return "\n".join(linhas)


# ------------------------------------------------------------------ padrões geométricos
def grade(w, h, f):
    return "\n".join("".join(f(x, y) for x in range(w)) for y in range(h))


def p_xadrez():
    return grade(18, 18, lambda x, y: "R" if (x // 3 + y // 3) % 2 else ".")


def p_listras():
    cores = "VOYGBP"
    return grade(18, 18, lambda x, y: cores[(y // 3) % 6])


def p_zigue():
    cores = "RYTP"
    return grade(24, 18, lambda x, y: cores[((y + abs((x % 12) - 6)) // 3) % 4])


def p_losangos():
    def f(x, y):
        d = abs((x % 8) - 4) + abs((y % 8) - 4)
        return "O" if d <= 1 else ("R" if d <= 3 else ".")
    return grade(17, 17, f)


def p_granny():
    cores = "PRYTBO"
    def f(x, y):
        d = max(abs(x - 8), abs(y - 8))
        return cores[d % 6]
    return grade(17, 17, f)


def p_bolinhas():
    def f(x, y):
        cx, cy = x % 6, y % 6
        if (y // 6) % 2:
            cx = (x + 3) % 6
        return "R" if (cx - 2.5) ** 2 + (cy - 2.5) ** 2 <= 2.6 else "."
    return grade(18, 18, f)


MINI_CORACAO = [".RR.RR.", "RRRRRRR", "RRRRRRR", ".RRRRR.", "..RRR..", "...R..."]


def p_coracoes():
    cores = "RPOB"
    def f(x, y):
        tx, ty = x % 9, y % 8
        if 1 <= tx <= 7 and 1 <= ty <= 6 and MINI_CORACAO[ty - 1][tx - 1] == "R":
            return cores[(x // 9 + 2 * (y // 8)) % 4]
        return "."
    return grade(18, 16, f)


def p_ondas():
    cores = "BCTW"
    import math
    def f(x, y):
        return cores[int((y + 1.6 * math.sin(x * 0.7)) // 3) % 4]
    return grade(20, 18, f)


def p_degrade():
    cores = "VOYLGTCBPR"
    return grade(18, 18, lambda x, y: cores[((x + y) // 4) % 10])


def p_tijolos():
    def f(x, y):
        if y % 3 == 2:
            return "."
        off = 3 if (y // 3) % 2 else 0
        return "." if (x + off) % 6 == 5 else ("V" if ((x + off) // 6 + y // 3) % 2 else "O")
    return grade(17, 17, f)


def p_alvo():
    cores = "RYBGPO"
    def f(x, y):
        d = ((x - 8.5) ** 2 + (y - 8.5) ** 2) ** 0.5
        return cores[int(d // 1.6) % 6] if d < 9.2 else "."
    return grade(18, 18, f)


def p_confete():
    rnd = random.Random(42)
    cores = "RYBGPOT"
    return grade(18, 18, lambda x, y: rnd.choice(cores) if rnd.random() < 0.35 else ".")


def p_estrelinhas():
    mini = ["..Y..", ".YYY.", "YYYYY", ".YYY.", ".Y.Y."]
    cores = "YRCP"
    def f(x, y):
        tx, ty = x % 6, y % 6
        if tx < 5 and ty < 5 and mini[ty][tx] == "Y":
            return cores[(x // 6 + y // 6) % 4]
        return "."
    return grade(17, 17, f)


def p_argyle():
    def f(x, y):
        tx, ty = x % 10, y % 10
        if abs(tx - 4.5) + abs(ty - 4.5) <= 4.6:
            return "P" if (x // 10 + y // 10) % 2 else "T"
        return "."
    return grade(20, 20, f)


PADROES_GEO = [
    ("xadrez", "Xadrez de Crochê", "Xadrez", "creme", p_xadrez,
     "Xadrez é o gráfico perfeito pra quem tá começando! São {L} pontos de largura e {A} carreiras, só com {N} cores, em blocos de três. Fica lindo em almofada e tapete. Salva pra fazer depois!"),
    ("listras-arco-iris", "Listras Arco-íris de Crochê", "Listras", "creme", p_listras,
     "Listras arco-íris pra quem não tem medo de cor! O gráfico tem {L} pontos por {A} carreiras, trocando de cor a cada três carreiras. Ótimo pra manta e cachecol. Salva esse vídeo pra fazer depois!"),
    ("zigue-zague", "Zigue-zague de Crochê", "Zigue-zague", "creme", p_zigue,
     "O zigue-zague é um clássico do crochê e esse aqui é bem colorido! São {L} pontos de largura e {A} carreiras, com {N} cores. Fica incrível em manta. Salva pra fazer depois!"),
    ("losangos", "Losangos de Crochê", "Losangos", "amarelinho", p_losangos,
     "Losangos em rosa e laranja pra deixar qualquer peça mais moderna! O gráfico tem {L} pontos por {A} carreiras e se repete fácil. Acompanha a agulha e salva esse vídeo pra fazer depois!"),
    ("granny-quadrado", "Quadrado Colorido de Crochê", "Quadrado Colorido", "creme", p_granny,
     "Um quadrado de cores que vai abrindo do centro pra fora, bem estilo granny! São {L} pontos por {A} carreiras, com {N} cores. Junta vários e vira uma manta. Salva pra fazer depois!"),
    ("bolinhas", "Bolinhas de Crochê", "Bolinhas", "azulzinho", p_bolinhas,
     "Bolinhas rosa num fundo azulzinho, fofura total! O gráfico tem {L} pontos de largura e {A} carreiras. Perfeito pra bolsa e capa de almofada. Salva esse vídeo e manda pra amiga do crochê!"),
    ("mini-coracoes", "Mini Corações de Crochê", "Mini Corações", "creme", p_coracoes,
     "Mini corações coloridos pra quem é apaixonada por crochê! São {L} pontos por {A} carreiras, com {N} cores de coração. Fica lindo em manta de bebê. Salva pra fazer depois!"),
    ("ondas", "Ondas do Mar de Crochê", "Ondas", "creme", p_ondas,
     "Ondas do mar em crochê, em tons de azul e turquesa! O gráfico tem {L} pontos de largura e {A} carreiras. Dá uma sensação de praia em qualquer peça. Salva esse vídeo pra fazer depois!"),
    ("degrade-arco-iris", "Degradê Arco-íris de Crochê", "Degradê", "creme", p_degrade,
     "Um degradê na diagonal com todas as cores do arco-íris! São {L} pontos por {A} carreiras e {N} cores. Fica perfeito em tapete. Salva pra fazer depois e me conta se você teria coragem!"),
    ("tijolinhos", "Tijolinhos de Crochê", "Tijolinhos", "creme", p_tijolos,
     "Tijolinhos em laranja e vermelho, um padrão super charmoso! O gráfico tem {L} pontos de largura e {A} carreiras. Ótimo pra treinar troca de cor. Salva esse vídeo pra fazer depois!"),
    ("alvo", "Círculos Coloridos de Crochê", "Círculos", "creme", p_alvo,
     "Círculos coloridos que hipnotizam! São {L} pontos por {A} carreiras, com {N} cores em anéis. Fica lindo em tapete redondo ou almofada. Salva pra fazer depois!"),
    ("confete", "Confete de Crochê", "Confete", "creme", p_confete,
     "Confete em crochê, pra quem ama uma festa! Pontinhos coloridos espalhados em {L} pontos de largura e {A} carreiras. Divertido e cheio de cor. Salva esse vídeo e marca a amiga mais animada!"),
    ("estrelinhas", "Estrelinhas de Crochê", "Estrelinhas", "lilas", p_estrelinhas,
     "Estrelinhas coloridas pra uma manta de sonhos! O gráfico tem {L} pontos por {A} carreiras e {N} cores. Acompanha a agulha e repete o padrão. Salva pra fazer depois!"),
    ("argyle", "Losango Argyle de Crochê", "Argyle", "creme", p_argyle,
     "O argyle é aquele losango clássico de suéter, agora em roxo e turquesa! São {L} pontos de largura e {A} carreiras. Elegante e fácil de repetir. Salva esse vídeo pra fazer depois!"),
]

LETRAS_ROTEIROS = {
    "A": "Letra A de crochê pra quem tem nome começando com A! Ana, Amanda, Alice, cadê vocês? São {L} pontos por {A} carreiras. Salva e manda pra uma A que você ama!",
    "B": "Letra B de crochê, pra Bia, Bruna e Bernardo! O gráfico tem {L} pontos de largura e {A} carreiras, com moldura rosa. Salva e marca alguém com B!",
    "C": "Letra C em crochê, pra Carla, Camila e Clara! São {L} pontos por {A} carreiras, fácil de fazer. Salva esse vídeo e manda pra alguém com C!",
    "D": "Letra D de crochê, pra Daniela, Davi e Duda! O gráfico tem {L} pontos de largura e {A} carreiras. Salva e marca quem tem nome com D!",
    "F": "Letra F em crochê, pra Fernanda, Fábio e Flávia! São {L} pontos por {A} carreiras, com moldura rosa. Salva esse vídeo e manda pra alguém com F!",
    "G": "Letra G de crochê, pra Gabriela, Giovana e Gustavo! O gráfico tem {L} pontos de largura e {A} carreiras. Salva e marca alguém com G!",
    "J": "Letra J em crochê, pra Júlia, João e Joana! São {L} pontos por {A} carreiras. Fica lindo em almofada de quarto. Salva e manda pra alguém com J!",
    "L": "Letra L de crochê, pra Laura, Luana e Lucas! O gráfico tem {L} pontos de largura e {A} carreiras. Salva esse vídeo e marca quem tem nome com L!",
    "M": "Letra M em crochê, pra Maria, Mariana e Miguel! São {L} pontos por {A} carreiras, com moldura azul. Salva e manda pra uma M especial!",
    "P": "Letra P de crochê, pra Paula, Pedro e Patrícia! O gráfico tem {L} pontos de largura e {A} carreiras. Salva e marca alguém com P!",
    "R": "Letra R em crochê, pra Rafaela, Renata e Rafael! São {L} pontos por {A} carreiras, com moldura roxa. Salva esse vídeo e manda pra alguém com R!",
    "S": "Letra S de crochê, pra Sofia, Sara e Samuel! O gráfico tem {L} pontos de largura e {A} carreiras. Salva e marca quem tem nome com S!",
}

# ordem de postagem: Natal primeiro (até dia 24), depois misturado
ORDEM_NATAL = ["arvore-natal", "boneco-neve", "presente", "bengala-doce", "estrela"]


def limpa(arte):
    linhas = [l for l in arte.strip("\n").split("\n")]
    w = max(len(l) for l in linhas)
    erros = [(i, len(l)) for i, l in enumerate(linhas) if len(l) != w]
    return linhas, w, erros


def montar():
    itens = []
    for id_, titulo, capa, fundo, arte, rot in ICONES:
        itens.append((id_, titulo, capa, fundo, arte, rot, True))
    for id_, titulo, capa, fundo, fn, rot in PADROES_GEO:
        itens.append((id_, titulo, capa, fundo, fn(), rot, False))
    for ch, rot in LETRAS_ROTEIROS.items():
        itens.append((f"letra-{ch.lower()}", f"Letra {ch} de Crochê", f"Letra {ch}", "creme", letra(ch), rot, False))
    return itens


def main():
    PADROES.mkdir(parents=True, exist_ok=True)
    itens = montar()
    problemas = 0
    saida = []
    for k, (id_, titulo, capa, fundo, arte, rot, margem) in enumerate(itens):
        linhas, w, erros = limpa(arte)
        if erros:
            problemas += 1
            print(f"!! {id_}: largura {w}, linhas erradas {erros}")
            continue
        if margem:
            linhas = ["." * (w + 2)] + ["." + l + "." for l in linhas] + ["." * (w + 2)]
        usados = sorted({c for l in linhas for c in l})
        cores = {".": {"nome": FUNDOS[fundo][0], "hex": FUNDOS[fundo][1]}}
        for c in usados:
            if c != ".":
                cores[c] = {"nome": COR[c][0], "hex": COR[c][1]}
        L, A, N = len(linhas[0]), len(linhas), len(cores)
        roteiro = rot.replace("{L}", str(L)).replace("{A}", str(A)).replace("{N}", str(N))
        p = {
            "id": id_, "titulo": titulo, "capa": capa, "subtitulo": "Gráfico ponto a ponto 🧶",
            "fundo": GRADIENTES[k % len(GRADIENTES)], "cores": cores, "linhas": linhas, "roteiro": roteiro,
        }
        (PADROES / f"{id_}.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
        saida.append(id_)
    # ordem de postagem
    resto = [i for i in saida if i not in ORDEM_NATAL]
    rnd = random.Random(7)
    geo = [i for i in resto if i in {g[0] for g in PADROES_GEO}]
    let = [i for i in resto if i.startswith("letra-")]
    ico = [i for i in resto if i not in geo and i not in let]
    for lst in (geo, let, ico):
        rnd.shuffle(lst)
    misturado = []
    while ico or geo or let:
        for lst in (ico, geo, ico, let):
            if lst:
                misturado.append(lst.pop(0))
    ordem = [i for i in ORDEM_NATAL if i in saida] + misturado
    (PADROES / "ordem.json").write_text(json.dumps(ordem, indent=1), encoding="utf-8")
    todos = sorted(p.stem for p in PADROES.glob("*.json") if p.stem != "ordem")
    imports = "\n".join(f"import p{n} from './{i}.json';" for n, i in enumerate(todos))
    lista = ", ".join(f"p{n} as Padrao" for n in range(len(todos)))
    (PADROES / "index.ts").write_text(
        f"// gerado por scripts/desenhos.py\nimport {{Padrao}} from '../tipos';\n{imports}\n\n"
        f"export const PADROES: Padrao[] = [{lista}];\n", encoding="utf-8")
    print(f"{len(saida)} desenhos novos, {problemas} com problema; ordem com {len(ordem)}")
    previa(ordem)


def previa(ids):
    from PIL import Image, ImageDraw
    cel, col = 220, 10
    lin = (len(ids) + col - 1) // col
    img = Image.new("RGB", (col * cel, lin * cel), "white")
    d = ImageDraw.Draw(img)
    for n, i in enumerate(ids):
        p = json.loads((PADROES / f"{i}.json").read_text(encoding="utf-8"))
        L, A = len(p["linhas"][0]), len(p["linhas"])
        s = min(190 // L, 190 // A)
        ox, oy = (n % col) * cel + 10, (n // col) * cel + 18
        d.text((ox, oy - 14), f"{n + 1}. {i}", fill="black")
        for y, linha in enumerate(p["linhas"]):
            for x, c in enumerate(linha):
                d.rectangle([ox + x * s, oy + y * s, ox + x * s + s - 2, oy + y * s + s - 2], fill=p["cores"][c]["hex"])
    (RAIZ / "out").mkdir(exist_ok=True)
    img.save(RAIZ / "out" / "previa.png")


if __name__ == "__main__":
    main()
