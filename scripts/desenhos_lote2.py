"""Lote 2 (2026-12-16): 50 reels em 5 formatos modelados nos virais do nicho (ver PESQUISA-VIRAIS.md).

Uso: python scripts/desenhos_lote2.py
Gera src/padroes/<id>.json, index.ts, ordem.json (só este lote), narracao/lote-2026-12-16.txt + .ordem.json e out/previa.png.
Formatos: aula | humor | adivinha | escolha | desenho.
Arte: linha mais curta que a largura total = metade esquerda + coluna central (é espelhada).
"""
import json
import sys
from collections import Counter

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from desenhos import COR, FUNDOS, GRADIENTES, PADROES, RAIZ, grade, previa  # noqa: E402

LOTE = "2026-12-16"
FUNDOS = dict(FUNDOS, noite=("Azul-noite", "#1B1F4B"))
HASH = ("#croche #crochê #crochet #graficodecroche #crochepassoapasso #artesanato #feitoamao "
        "#tapestrycrochet #pixelcrochet #crocheteira #crochebrasil #crocheparainiciantes")

FORMATO = {
    "aula": ("📚 AULA GRÁTIS", "Siga pra próxima aula! 📚"),
    "humor": ("😂 SÓ CROCHETEIRA ENTENDE", "Marca a amiga crocheteira! 😂"),
    "adivinha": ("🤔 ADIVINHA O DESENHO", "Acertou? Comenta aí! 👇"),
    "escolha": ("👇 QUAL VOCÊ FARIA?", "Comenta o número! 👇"),
    "desenho": ("🧶 GRÁFICO PONTO A PONTO", "Salve pra fazer depois! 💖"),
}


def meia(txt, total):
    """Espelha as linhas com metade+centro; linhas já completas passam direto."""
    saida = []
    for l in txt.split():
        if len(l) == (total + 1) // 2:
            l = l + l[:-1][::-1]
        if len(l) != total:
            raise SystemExit(f"linha errada ({len(l)} != {total}): {l}\n{txt}")
        saida.append(l)
    return "\n".join(saida)


def quatro(mini, trocas):
    """Quatro versões do mesmo mini desenho 9x9, uma em cada canto."""
    m = meia(mini, 9).split("\n")
    assert len(m) == 9, len(m)
    v = [["".join(t.get(c, c) for c in l) for l in m] for t in trocas]
    linhas = [a + "." + b for a, b in zip(v[0], v[1])] + ["." * 19] + [a + "." + b for a, b in zip(v[2], v[3])]
    return "\n".join(linhas)


def novelo():
    def f(x, y):
        if (x - 6) ** 2 + (y - 6) ** 2 <= 40:
            return "R" if ((x + y) // 2) % 2 else "N"
        return "R" if y == 12 and x > 8 else "."
    return grade(15, 13, f)


def fogos():
    def f(x, y):
        dx, dy = abs(x - 8), abs(y - 8)
        r = max(dx, dy)
        if dx == 0 or dy == 0 or dx == dy:
            if dx == dy and r > 6:
                return "."
            return "WYYOORRPP"[r]
        if (dx, dy) in {(3, 7), (7, 3), (2, 5), (5, 2)}:
            return "C"
        return "."
    return grade(17, 17, f)


def ano():
    n = {"2": ["####.", "....#", "....#", ".###.", "#....", "#....", "#####"],
         "0": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
         "7": ["#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."]}
    def par(a, ca, b, cb):
        return [x.replace("#", ca) + "." + y.replace("#", cb) for x, y in zip(n[a], n[b])]
    return "\n".join(par("2", "Y", "0", "R") + ["." * 11] + par("2", "C", "7", "L"))


def vichy(a, b, n, lado=3):
    def f(x, y):
        k = (x // lado) % 2 + (y // lado) % 2
        return "W" if k == 0 else (b if k == 1 else a)
    return grade(n, n, f)


def coracao_listrado():
    m = meia(""".RRR... RRRRR.. RRRRRR. RRRRRRR RRRRRRR RRRRRRR .RRRRRR ..RRRRR ...RRRR ....RRR .....RR ......R""", 13).split("\n")
    return "\n".join("".join(c if c == "." else ("RN"[((x + y) // 2) % 2]) for x, c in enumerate(l)) for y, l in enumerate(m))


MARGARIDA = [".....WW", ".WW..WW", ".WWW.WW", "..WWWWW", "...WWYY", "WWWWYYY", "WWWWYYO",
             "WWWWYYY", "...WWYY", "..WWWWW", ".WWW.WW", ".WW..WW", ".....WW"]
GIRASSOL = [l.replace("O", "M").replace("Y", "M").replace("W", "Y") for l in MARGARIDA] + \
           ["......G", "GG....G", ".GGG..G", "...GGGG"]
M_GATO = "A.... AA... AAAAA AAAAA AKAAA AAAAN AAAKA .AAAA ..AAA"
M_TULIPA = "A...A AA.AA AAAAA AAAAA .AAAA ....G GG..G .GG.G ..GGG"
M_CORACAO = ".AAA. AAAAA AWAAA AAAAA AAAAA .AAAA ..AAA ...AA ....A"
M_COGU = "...AA ..AAA .AWAA AAAAW AAAAA ...SS ...SS ..SSS ..SSS"
M_BORB = "...K. AAA.K AYAAK AAAAK .AAAK BBBBK BYBBK BBB.K ....K"

# id: (formato, gancho na tela, nome curto, fundo, arte, roteiro, pergunta da legenda do post)
D = {}


def add(id_, fmt, gancho, nome, fundo, arte, roteiro, pergunta):
    assert id_ not in D
    D[id_] = (fmt, gancho, nome, fundo, arte, " ".join(roteiro.split()), pergunta)


# ---------------------------------------------------------------- Natal e Ano Novo
add("papai-noel", "desenho", "O Papai Noel mais fofo do crochê!", "Papai Noel", "azulzinho", meia("""
......W .....VV ....VVV ...VVVV ..VVVVV .WWWWWW .WWWWWW ..SSSSS ..SKSSS ..SNSSV .WWWWWW .WWWWWV ..WWWWW ...WWWW .....WW
""", 13), """Quer ver um Papai Noel nascer ponto a ponto? Olha só! São {L} pontos por {A} carreiras. A barba vem primeiro,
depois o rostinho, e o gorro fica por último. Serve pra almofada, tapetinho ou quadrinho. Salva agora e manda pra quem ama Natal!""",
    "Você faria em almofada, tapete ou quadrinho?")
add("rena", "desenho", "Essa rena é fofa demais!", "Rena", "verdinho", meia("""
K..K... K.KK... KKK.... ..KK... ...MMMM .M.MMMM MMMMMMM ..MKMMM ..MKMMM ..MMMMM ..MMSSV ..MSSVV ...SSSV ....SSS
""", 13), """Essa rena de nariz vermelho vai roubar a cena! O gráfico tem {L} pontos de largura e {A} carreiras. Repara que o
focinho aparece logo no começo, e os chifres só no finalzinho. Qual nome você daria pra ela? Me conta nos comentários!""",
    "Que nome você daria pra essa rena?")
add("sino", "desenho", "Um sino pra guardar e fazer!", "Sino de Natal", "rosinha", meia("""
......R ...RR.R ....RRR .....YY ....YYY ...YYYY ...YYYY ...YYYY ..YYYYY ..YYYYY .OOOOOO YYYYYYY .....OO ......O
""", 13), """Sininho dourado com laço rosa: simples, rápido e lindo! São {L} pontos por {A} carreiras, e quase tudo é amarelo,
então tem pouca troca de cor. Ótimo pra quem tá começando. Salva esse gráfico e já separa o fio!""",
    "Já tem fio amarelo aí na sua caixinha?")
add("ano-2027", "desenho", "2027 em crochê! Salva esse gráfico", "2027", "noite", ano(),
    """Bora entrar em dois mil e vinte e sete fazendo crochê? Esse gráfico tem {L} pontos por {A} carreiras, e cada número tem uma
cor. Agora me conta: qual peça você quer muito aprender no ano novo? Escreve aqui e volta pra ver se conseguiu!""",
    "Qual peça você quer aprender em 2027?")
add("fogos", "desenho", "Fogos de artifício em crochê!", "Fogos", "noite", fogos(),
    """Três, dois, um... olha esses fogos de crochê! E esse não faz barulho nem assusta os bichinhos. São {L} pontos por {A}
carreiras, num fundo azul bem escuro, que faz as cores brilharem. Salva e manda pra alguém especial!""",
    "Pra quem você mandaria esses fogos?")
add("taca", "desenho", "Um brinde às crocheteiras!", "Brinde", "lilas", meia("""
Y..Y.. ...Y.Y .KKKKK .KWWWW .KYYYY .KYWYY .KYYYY ..KYYW ..KYYY ...KYY ....KK .....K .....K .....K ...KKK ..KKKK
""", 11), """Um brinde a você, que desmanchou, tentou de novo e não desistiu do crochê! Essa tacinha tem {L} pontos por {A} carreiras
e combina com porta-copo de festa. Marca aquela amiga crocheteira que merece esse brinde!""",
    "Qual amiga crocheteira merece esse brinde?")
add("trevo", "desenho", "Crochê da sorte! Salva esse", "Trevo da Sorte", "amarelinho", meia("""
....GG. ....GGG .GG.GGG GGGG.GG GGGGG.L .GGGLLL GGGGG.L GGGG.GG .GG.GGG ....GGG ....GG. ......L .....L.
""".replace(".....L.", "......L"), 13), """Trevo de quatro folhas, pra dar sorte o ano inteiro! São {L} pontos por {A} carreiras, só com dois tons de verde.
Fica lindo em chaveiro, e é um presentinho que cabe em qualquer bolso. Manda pra quem tá precisando de sorte!""",
    "Pra quem você daria esse trevo da sorte?")

# ---------------------------------------------------------------- aulas
add("aula-quadradinho", "aula", "Como ler gráfico: Aula 1", "Como ler gráfico", "creme",
    meia(M_CORACAO.replace("A", "R").replace("W", "N"), 9),
    """Nunca entendeu gráfico de crochê? É mais fácil do que parece. Cada quadradinho é um ponto. Só isso! A cor do quadradinho é a
cor do fio. Então esse coração tem {L} pontos em cada carreira, e {A} carreiras. Segue a página, que tem a aula dois!""",
    "Você já sabia ler gráfico ou aprendeu agora?")
add("aula-onde-comeca", "aula", "Onde começa o gráfico? Aula 2", "Onde começa?", "amarelinho",
    meia("....B ...BB ..BBB .BBBB BBBBB ...BB ...BB ...BB ...BB", 9),
    """Todo mundo erra isso no começo: o gráfico não se lê de cima pra baixo. Você começa embaixo, no cantinho direito, e vai
subindo. Olha a agulha: primeira carreira da direita pra esquerda. Salva essa aula pra não esquecer!""",
    "Você também já começou um gráfico por cima? 😅")
add("aula-vira", "aula", "Virou o trabalho, virou o lado! Aula 3", "Virou, mudou!", "creme",
    grade(9, 8, lambda x, y: "T" if y % 2 else "O"),
    """Seu desenho sai ao contrário? Pode ser isso aqui! Quando você vira o trabalho, o lado da leitura também vira. Carreira turquesa,
da direita pra esquerda. Carreira laranja, da esquerda pra direita. Acompanha a agulha e salva!""",
    "Isso já aconteceu com você? Conta aqui!")
add("aula-troca-cor", "aula", "Troca de cor sem erro! Aula 4", "Troca de cor", "creme",
    grade(10, 10, lambda x, y: "P" if x > y else "Y"),
    """O segredo da troca de cor limpinha: troque antes da hora! Faça o ponto baixo, mas na última laçada já puxe a cor nova. Assim o
próximo ponto nasce inteiro na cor certa. Testa nesse gráfico de {L} por {A}, e me conta se funcionou!""",
    "Você trocava a cor antes ou depois?")
add("aula-fio-escondido", "aula", "Onde vai o fio que sobra? Aula 5", "Fio escondido", "azulzinho", novelo(),
    """O que fazer com a cor que você não tá usando? Não corta! Deixa o fio deitado em cima da carreira e faz os pontos por cima dele.
Ele fica escondido e anda junto com você. Isso se chama fio conduzido. Salva pra treinar depois!""",
    "Você já conhecia o fio conduzido?")
add("aula-tamanho", "aula", "1 gráfico, vários tamanhos! Aula 6", "Muda o tamanho", "rosinha", meia("""
....PPP ...P... ..P.... ..P.... PPPPPPP PYYYYYY PPPPPPP PRRRRRR PPPPPPP PYYYYYY PPPPPPP .PPPPPP
""", 13), """Sabia que o mesmo gráfico pode virar chaveiro ou tapete? Quem manda é o fio! Com fio fininho e agulha pequena, fica mini. Com
barbante grosso e agulha maior, fica grandão. O número de pontos não muda: {L} por {A}. Qual você faria?""",
    "Chaveiro ou tapete? Qual você faria com esse gráfico?")
add("aula-torto", "aula", "Seu crochê fica torto? Aula 7", "Crochê torto?", "creme", """
..........G
.........GG
........GGG
.......GGG.
G.....GGG..
GG...GGG...
GGG.GGG....
.GGGGG.....
..GGG......
...G.......
""", """Seu crochê vai fechando e fica torto? Você tá perdendo ponto na pontinha! Conta os pontos no fim de cada carreira: tem que dar
sempre o mesmo número. Nesse gráfico são {L}, do começo ao fim. Manda pra amiga que vive desmanchando!""",
    "Quem aí também já fez um quadrado virar triângulo? 😂")
add("aula-primeira-flor", "aula", "Seu 1º gráfico é esse! Aula 8", "Primeira flor", "verdinho",
    meia("..RR. .RRRR RRRRR RRRYY .RRYY RRRYY RRRRR .RRRR ..RR.", 9),
    """Nunca fez um gráfico na vida? Começa por esse! Essa florzinha tem só {L} pontos por {A} carreiras, com rosa, amarelo e o
fundo. Dá pra treinar leitura e troca de cor de uma vez. Faz a sua e me conta como ficou!""",
    "Esse seria o seu primeiro gráfico?")

# ---------------------------------------------------------------- humor / identificação
add("so-mais-uma", "humor", "“Só mais uma carreira...”", "Só mais uma carreira", "lilas", meia("""
.VV.... VVVKKKK VVKWWWW .KWWWWK .KWWWWK KWWWWWK KWWWWWKKKKWWK KWWWWWW KWWWWWW .KWWWWW .KWWWWW ..KWWWW ..KKKKK .KK....
""", 13), """Só mais uma carreira e eu vou dormir. Aí você olha o relógio... e são três da manhã! Quem mais é assim? A gente não faz
crochê, é o crochê que faz a gente perder a hora. Marca a amiga que também mente pra si mesma!""",
    "Até que horas você já ficou acordada fazendo crochê?")
add("so-uma-linha", "humor", "“Mas é só uma linha...”", "“É só uma linha”", "creme", coracao_listrado(),
    """Tudo isso por uma linha? Quem faz crochê já ouviu essa! Só que ninguém vê as horas sentada, a carreira desmanchada e a dor nas
costas. Não é só linha: é tempo, é técnica e é carinho. Compartilha, pra mais gente dar valor!""",
    "Qual frase você mais escuta sobre o seu crochê?")
add("mais-fio", "humor", "“Eu não preciso de mais fio”", "Mais um fio?", "amarelinho", meia("""
..RR.YY .RNRRYO .RRRRYY TTTTTTT TTTTTTT TTTTWWT TTTTWWW TTTTTWW TTTTTTW TTTTTTT TTTTTTT
""", 13), """Eu prometi que não ia comprar mais fio. Mas era uma cor linda! E tava me olhando! E eu nem tenho esse tom... quer dizer,
tenho três parecidos. Quem entra só pra dar uma olhadinha e sai com a sacola cheia? Confessa aqui!""",
    "Confessa: quantos novelos você tem guardados?")
add("desmancha", "humor", "Quando o erro foi 10 carreiras atrás...", "Vai desmanchar?", "azulzinho", meia("""
....KKK ..KKYYY .KYYYYY .KYYYYY KYYKYYY KYYKYYY KYYCYYY KYYCYYY KYYCYKK .KYCKYY .KYYYYY ..KKYYY ....KKK
""", 13), """Aquele momento em que você descobre um erro... dez carreiras atrás! Você respira fundo, olha pro teto, e pensa: será que alguém
vai perceber? Me conta a verdade: você desmancha tudo, ou finge que não viu?""",
    "Você desmancha ou finge que não viu? 😂")
add("cafe-croche", "humor", "Meu plano pra hoje:", "Café e crochê", "creme", """
...X...X......
....X...X.....
...X...X......
..............
KKKKKKKKKKK...
KMMMMMMMMMKKK.
KRRRRRRRRRK..K
KRRWWRWWRRK..K
KRRWWWWWRRK..K
KRRRWWWRRRKKK.
KRRRRWRRRRK...
.KRRRRRRRK....
..KKKKKKK.....
XXXXXXXXXXX...
""", """Meu plano pra hoje: café quentinho, crochê no colo e ninguém me chamando. Meu dia de verdade: o café esfriou, eu perdi a conta
e já me chamaram quatro vezes! Se você também é do time café e crochê, deixa um coração aqui!""",
    "Café, chá ou suco pra acompanhar o crochê?")
add("leva-junto", "humor", "O crochê vai junto, sim!", "Crochê no ônibus", "verdinho", """
.KKKKKKKKKKKKKK.
KYYYYYYYYYYYYYYK
KYCCYCCYCCYCCCYK
KYCCYCCYCCYCCCYK
KYCCYCCYCCYCCCYK
KYYYYYYYYYYYYYYK
KOOOOOOOOOOOOOOK
KYYYYYYYYYYYYWYK
KYYKKYYYYYKKYYYK
.KKXXKKKKKXXKKK.
...KK.....KK....
""", """No ônibus, no médico, na fila do banco: a agulha vai junto! Crocheteira não espera, crocheteira adianta carreira. E sempre tem
alguém que pergunta: ai, você que faz? Conta pra mim: qual o lugar mais estranho onde você já fez crochê?""",
    "Qual o lugar mais estranho onde você já fez crochê?")
add("cofrinho", "humor", "“Faz mais barato pra mim?”", "Valorize seu crochê", "azulzinho", """
......YYY......
......YYY......
..N..NKKKNNN...
..NNNNNNNNNNN..
.NNNNNNNNNNNNN.
NNKNNNNNNNNNNNN
RNNNNNNNNNNNNNR
RNNNNNNNNNNNNN.
NNNNNNNNNNNNNN.
.NNNNNNNNNNNNN.
..NNNNNNNNNNN..
...NN.....NN...
...NN.....NN...
""", """Faz mais barato pra mim? Toda crocheteira já ouviu isso! Então anota: no preço entra o fio, as suas horas e o seu cuidado. Quem
valoriza o feito à mão entende. Não tenha vergonha de cobrar! Manda pra amiga que cobra barato demais!""",
    "Você já cobrou menos do que devia? Conta aqui!")
add("internet-ensinou", "humor", "Quem te ensinou a fazer crochê?", "Quem te ensinou?", "lilas", meia("""
.KKKKK KKKKKX KCCCCC KCCCCC KCCWCCCCCCK KCCWWWCCCCK KCCWWWWWCCK KCCWWWCCCCK KCCWCCCCCCK KCCCCC KCCCCC KKKKKK KKKKKX .KKKKK
""", 11), """Quem te ensinou a fazer crochê? A minha resposta: o botão de pausar! Pausa, volta, erra, desmancha, e assiste tudo de novo.
Ponto por ponto, a gente aprende. Você aprendeu com a mãe, com a vó, ou com o vídeo? Me conta!""",
    "Mãe, vó ou vídeo: quem te ensinou?")

# ---------------------------------------------------------------- adivinha
add("adivinha-sapo", "adivinha", "O que vai aparecer aqui? 🤔", "Sapinho", "rosinha", meia("""
.GGG... GWWWG.. GWKWGGG GWWWGGG GGGGGGG GGGGGGG GNGGGGG GKGGGGG .GKKKKK .GGGGGG ..LLLLL ..LLLLL .GGLLLL GGG.GGG
""", 13), """Duvido você adivinhar antes do final! Vou dar uma dica: ele adora chuva, vive pulando e canta a noite inteira. Olha os pontos
aparecendo, de baixo pra cima... E aí, já sabe? Comenta rápido, antes de acabar!""",
    "Em qual carreira você descobriu?")
add("adivinha-abelha", "adivinha", "Você consegue adivinhar? 🤔", "Abelhinha", "verdinho", meia("""
..K.... ...K... ....YYY ...YKYY ...YYYY CC.YYKK CCCKKKK CCCYYYY .CCKKKK ...YYYY ...KKKK ....YYY ......K
""", 13), """Só os olhos mais rápidos descobrem esse! A dica é: trabalha o dia todo, ama flor, e é melhor não mexer com ela. As listras já
entregam, né? Escreve a resposta nos comentários antes da última carreira!""",
    "Descobriu nas listras ou só no final?")
add("adivinha-abacaxi", "adivinha", "Que fruta é essa? 🤔", "Abacaxi", "azulzinho", meia("""
..G..G G.GG.G .GGGGG ..GGGG ...GGG ..OYOY .OYOYO .YOYOY .OYOYO .YOYOY .OYOYO ..OYOY ...OYO
""", 11), """Que fruta tá nascendo aqui? Dica: ela usa coroa, mas não é rainha, e por fora espeta um pouquinho. Vai olhando o xadrezinho
laranja e amarelo subir... Já descobriu? Comenta aí e marca alguém pra adivinhar também!""",
    "Acertou a fruta antes da coroa aparecer?")
add("adivinha-cogumelo", "adivinha", "Muita gente só descobre no final! 🤔", "Cogumelo", "azulzinho", meia("""
....VVV ..VVVVV .VVWWVV .VVWWVV VVVVVWW VWVVVWW VVVVVVV .VVVVVV ...SSSS ...SKSS ...SSSS ...SSSN ...SSSS ....SSS
""", 13), """Presta atenção, que esse engana! Começa parecendo um rostinho, mas não é gente. Dica: nasce no chão da floresta e usa um chapéu
vermelho de bolinhas. Já sabe o que é? Comenta antes do chapéu ficar pronto!""",
    "No começo, o que você achou que era?")
add("adivinha-foguete", "adivinha", "Pra onde isso vai? 🤔", "Foguete", "noite", meia("""
.....V ....VV ...VVV ...WWW ...WWW ...WBB ...WBB ...WWW ..VWWW .VVWWW VVVWWW VV.XXX ....OO ....YO .....Y
""", 11), """Começa com fogo embaixo e termina lá no céu. O que é, o que é? Dica: criança ama, e quem viaja nele precisa de capacete! Olha
com calma, carreira por carreira. Comenta sua resposta e chama uma criança pra adivinhar junto!""",
    "As crianças da sua casa acertaram?")
add("adivinha-dino", "adivinha", "Que bicho é esse? 🤔", "Dinossauro", "amarelinho", """
........GGGGGG.
........GGKGGGG
........GGGGGGG
........GGGWWWW
G.......GGGG...
G......GGGGGGG.
GG...GGGGGG..G.
GGGGGGGGLLG....
.GGGGGGGLLG....
..GGGGGGLLG....
...GGGGGLG.....
....GGG.GG.....
....GG...G.....
....GGG..GG....
""", """Primeiro aparecem os pés, depois a cauda... que bicho é esse? Dica: ele é enorme, tem bracinho curto, e faz muito, muito tempo
que ninguém vê um por aí! Comenta o nome dele, e salva o gráfico, porque vira uma blusa infantil linda!""",
    "Acertou o bicho? Pra qual criança você faria?")
add("adivinha-caranguejo", "adivinha", "Quem mora na praia? 🤔", "Caranguejo", "creme", meia("""
VV.V.... V..V.... VVVV.W.. .VV..K.. ..V..V.. ..VVVVVV ...VVVVV .VVVVVVV V.VVVKVV .VVVVVKK V..VVVVV ..V.V...
""", 15), """Férias chegando, e esse aqui mora na praia! Só que ele não anda pra frente, anda de ladinho. Já descobriu? Espera as garras
aparecerem lá em cima, que fica fácil. Comenta o nome dele, e salva pra fazer numa bolsa de praia!""",
    "Descobriu antes das garras?")
add("adivinha-joaninha", "adivinha", "Pequenininha e de bolinhas! 🤔", "Joaninha", "verdinho", meia("""
..K.... ...K... ....KKK ...KWKK ..VVVVK .VVVVVK .VKKVVK VVKKVVK VVVVVVK VVVVKVK .VKVVVK .VVVVVK ..VVVVK ....VVK
""", 13), """Dizem que quando ela pousa em você, dá sorte! Já sabe quem é? Dica: é pequenininha, vermelha, e cheia de bolinhas pretas. Vai
acompanhando cada carreira subir. Se você acertou, escreve o nome dela aqui embaixo!""",
    "Uma dessas já pousou em você?")

# ---------------------------------------------------------------- escolha
add("escolha-gato", "escolha", "Qual gatinho é o seu? 1, 2, 3 ou 4", "Qual gatinho?", "rosinha",
    quatro(M_GATO, [{"A": "O"}, {"A": "X"}, {"A": "W"}, {"A": "M"}]),
    """Qual desses gatinhos parece com o seu? O um é o laranjinha, o dois é o cinza, o três é o branquinho, e o quatro é o marrom. Só
não vale escolher todos! Comenta o número, e me conta o nome do seu gato!""",
    "Comenta o número e o nome do seu gatinho!")
add("escolha-tulipa", "escolha", "Você só pode escolher UMA!", "Qual tulipa?", "azulzinho",
    quatro(M_TULIPA, [{"A": "R"}, {"A": "Y"}, {"A": "P"}, {"A": "V"}]),
    """Você só pode levar uma tulipa pra casa. Qual vai ser? Um, rosa. Dois, amarela. Três, roxa. Quatro, vermelha. Eu fico em dúvida
toda vez! Comenta o seu número, e manda pra uma amiga, pra ver se ela escolhe igual!""",
    "Rosa, amarela, roxa ou vermelha?")
add("escolha-coracao", "escolha", "Qual cor combina com você?", "Qual coração?", "creme",
    quatro(M_CORACAO, [{"A": "V"}, {"A": "P"}, {"A": "T", "W": "Y"}, {"A": "O"}]),
    """Qual coração é a sua cara? O um é vermelho, dos apaixonados. O dois é roxo, dos criativos. O três é turquesa, dos tranquilos. E o
quatro é laranja, de quem tá sempre animado! Comenta seu número, e marca quem é o contrário de você!""",
    "Apaixonada, criativa, tranquila ou animada?")
add("escolha-cogumelo", "escolha", "Qual cogumelo você faria?", "Qual cogumelo?", "verdinho",
    quatro(M_COGU, [{"A": "V"}, {"A": "R"}, {"A": "B"}, {"A": "O"}]),
    """Quatro cogumelos, e só dá tempo de fazer um hoje. Vermelho, rosa, azul ou laranja? Cada um tem nove pontos por nove carreiras, então
é rapidinho e vira chaveiro. Comenta um, dois, três ou quatro! Quero ver qual ganha!""",
    "Um, dois, três ou quatro?")
add("escolha-xadrez", "escolha", "Qual xadrez ficaria na sua mesa?", "Qual xadrez?", "lilas",
    "" ,
    """Qual xadrez vai pra sua mesa? Um, vermelho com rosa, bem cantina. Dois, verde, com cara de sítio. Três, azul, fresquinho. Quatro,
laranja com amarelo, puro sol! Todos são feitos com o mesmo gráfico. Comenta o seu número!""",
    "Cantina, sítio, fresquinho ou sol?")
add("escolha-borboleta", "escolha", "Qual borboleta pousaria em você?", "Qual borboleta?", "amarelinho",
    quatro(M_BORB, [{"A": "R", "B": "P"}, {"A": "B", "B": "C"}, {"A": "O", "B": "V"}, {"A": "G", "B": "L"}]),
    """Fecha o olho e imagina: uma borboleta pousou em você. De que cor ela é? Um, rosa com roxo. Dois, azul. Três, laranja com vermelho.
Quatro, verdinha. Me conta o número, e salva, porque as quatro cabem no mesmo gráfico!""",
    "Qual das quatro pousou em você?")

# ---------------------------------------------------------------- desenhos
add("xadrez-piquenique", "desenho", "O xadrez mais fácil do crochê!", "Xadrez Piquenique", "creme", vichy("G", "L", 18),
    """Parece difícil, mas esse xadrez é só conta de três! Três pontos de uma cor, três pontos da outra, por três carreiras. São só três
tons: verde, verde-claro e branco. Fica lindo em bolsa, almofada e toalha de piquenique. Salva, que você vai querer!""",
    "Bolsa, almofada ou toalha de piquenique?")
add("galinha", "desenho", "A galinha que toda cozinha precisa!", "Galinha", "azulzinho", meia("""
....VV ...VVV ...WWW ..WWWW ..WKWW ..WWOO ..WWWV .WWWWV WWWWWW WXWWWW WXWWWW .WWWWW ..WWWW ...O.. ..OO..
""", 11), """Cozinha de respeito tem que ter uma galinha de crochê! Essa tem {L} pontos por {A} carreiras, e quase tudo é branco, então rende
rápido. Faz em descanso de panela, ou em pano de prato. Me conta: qual nome você daria pra ela?""",
    "Que nome essa galinha merece?")
add("margarida", "desenho", "Margarida fácil: salva esse gráfico!", "Margarida", "verdao", meia(" ".join(MARGARIDA), 13),
    """Tem flor mais alegre do que margarida? Essa tem {L} pontos por {A} carreiras, com pétala branca e miolinho amarelo. Junta quatro
iguais, e você tem uma almofada. Junta vinte, e vira manta! Salva agora, pra não perder no meio dos vídeos!""",
    "Almofada ou manta de margaridas?")
add("tulipa", "desenho", "Flor que nunca murcha!", "Tulipa", "amarelinho", meia("""
R...R RR.RR RRRRR RRNRR RRRRR .RRRR ..RRR ....G ....G G...G GG..G .GG.G .GGGG ..GGG ....G
""", 9), """Uma flor que nunca murcha e não precisa de água! Essa tulipa tem só {L} pontos de largura por {A} carreiras, perfeita pra
marcador de página. Faz com rosa, ou com a cor favorita de quem vai ganhar. Pra quem você daria essa?""",
    "Pra quem você daria essa flor?")
add("capivara", "desenho", "Capivara com laranja na cabeça!", "Capivara", "verdinho", """
............G...
...........OO...
...........OO...
..........MMMMM.
..........MKMMMM
..........MMMMMK
...MMMMMMMMMMMMM
..MMMMMMMMMMMMM.
.MMMMMMMMMMMM...
.MMMMMMMMMMMM...
.MMMMMMMMMMMM...
.MMMMMMMMMMMM...
..MM.MM..MM.MM..
..MM.MM..MM.MM..
""", """O bicho mais tranquilo do Brasil, agora em crochê: capivara, com laranja na cabeça e tudo! São {L} pontos por {A} carreiras, e o
corpo é quase todo marrom, bem fácil. Manda pra aquela amiga que nunca se estressa com nada!""",
    "Qual amiga é calma igual a capivara?")
add("cachorrinho", "desenho", "Esse focinho derrete qualquer um!", "Cachorrinho", "azulzinho", meia("""
...SSSS MMSSSSS MMSSSSS MMSSSSS MMSKSSS MMSKSSS MMSSSSS .MSSWKK ..SSWWK ..SWWKK ...SWWR ....SSR
""", 13), """Olha essa linguinha de fora! Esse cachorrinho tem {L} pontos por {A} carreiras, com orelhinha marrom e focinho escuro. Fica demais
em caminha de pet, ou numa almofada. Time cachorro, cadê vocês? Escreve aqui o nome do seu!""",
    "Qual o nome do seu cachorro?")
add("coelhinho", "desenho", "Coelhinho pra manta de bebê!", "Coelhinho", "rosinha", meia("""
.WWW.. .WNW.. .WNW.. .WNW.. .WWWWW WWWWWW WWWWWW WWKWWW WWKWWW WNWWWR WWWWKW .WWWWW ..WWWW
""", 11), """Vai ter bebê na família? Salva esse coelhinho! São {L} pontos por {A} carreiras, todo branquinho, com orelha rosa. Repete ele numa
manta, e fica um presente que a mãe guarda pra sempre. Manda pra quem tá esperando neném!""",
    "Tem bebê chegando na família?")
add("girassol", "desenho", "Girassol pra iluminar a casa!", "Girassol", "azulzinho", meia(" ".join(GIRASSOL), 13),
    """Se a sua casa tá precisando de sol, faz esse girassol! O gráfico tem {L} pontos por {A} carreiras. Primeiro nasce o cabinho, depois as
folhas, e aí ele abre inteirinho. Fica lindo em tapete de entrada. Salva, e marca a sua amiga girassol!""",
    "Quem é a amiga girassol da sua vida?")
add("panda", "desenho", "Panda: quase só 2 cores!", "Panda", "verdinho", meia("""
.KK.... KKKWWWW KKWWWWW .WWWWWW WWWWWWW WWKKWWW WKWKWWW WKKKWWW WWWWWWK WNNWWKW .WWWWWW ..WWWWW
""", 13), """Pandinha fofo, quase todo em preto e branco! São {L} pontos por {A} carreiras, e o segredo tá nas manchinhas dos olhos: conta
direitinho, que dá certo. Fica lindo em mochila infantil. Você faria pra quem? Me conta aqui!""",
    "Pra quem você faria esse panda?")
add("polvo", "desenho", "Polvinho fofo pra salvar já!", "Polvo", "azulzinho", meia("""
...PPPP ..PPPPP .PPPPPP .PPPPPP .PWWPPP .PWKPPP .PPPPPP .PNPPKK .PPPPPP PPPPPPP P.PP.PP P.P..P. PP.PP.P
""", 13), """Com oito braços, imagina quanto crochê ele faz por dia! Esse polvinho roxo tem {L} pontos por {A} carreiras. Começa pelos
tentáculos, que são a parte mais chatinha, e depois é só alegria. Se você queria mais braços pra crochetar, comenta: eu!""",
    "Se tivesse oito braços, quantas peças você faria ao mesmo tempo?")
add("abacate", "desenho", "Abacate feliz em crochê!", "Abacate", "rosinha", meia("""
....GG ...GLL ...GLL ..GLLL ..GLLL .GLLLL .GLLMM GLLMMM GLLMKMKMLLG GLLMMM GLLLMM .GLLLL ..GGGG
""", 11), """Abacate: com açúcar, ou com sal? Enquanto você decide, olha que fofo esse aqui, com carinha no caroço! São {L} pontos por {A}
carreiras, e dá um porta-copo ótimo. Agora me responde nos comentários, que essa briga é séria!""",
    "Abacate com açúcar ou com sal? 🥑")
add("baleia", "desenho", "Baleia pra quarto de criança!", "Baleia", "amarelinho", """
....C.C.........
.....C..........
.....C.......B.B
...BBBBB.....BBB
..BBBBBBB.....B.
.BBBBBBBBB...BB.
BBBBBBBBBBBBBBB.
BKBBBBBBBBBBBBB.
BBBBBBBBBBBBBB..
CCCCCBBBBBBBB...
.CCCCCCCBBBB....
..CCCCCCCC......
""", """Essa baleinha vai direto pro quarto das crianças! São {L} pontos por {A} carreiras, só com dois azuis e o olhinho escuro. Até o
esguicho de água aparece, olha lá em cima! Salva pra fazer num quadrinho ou numa almofada!""",
    "Quadrinho ou almofada?")
add("raposa", "desenho", "Raposinha que todo mundo vai pedir!", "Raposa", "verdinho", meia("""
O...... OO..... OKO.OOO OOOOOOO OOOOOOO OOOOOOO OOKOOOO WWKOOOO WWWWOOO .WWWWOO ..WWWWO ...WWWK ....WWK
""", 13), """Essa raposinha é esperta: parece difícil, mas não é! São {L} pontos por {A} carreiras, com laranja, branco e só uns pontinhos
escuros. Começa pelo focinho, e vai abrindo até as orelhas. Salva esse gráfico e me conta se você faria!""",
    "Você encararia essa raposa?")

# 4 xadrezes de verdade (mesmo gráfico, cores diferentes)
_v = [vichy(a, b, 9, 1).split("\n") for a, b in (("V", "N"), ("G", "L"), ("B", "C"), ("O", "Y"))]
_e = D["escolha-xadrez"]
D["escolha-xadrez"] = (*_e[:4], "\n".join([a + "." + b for a, b in zip(_v[0], _v[1])] + ["." * 19]
                                         + [a + "." + b for a, b in zip(_v[2], _v[3])]), *_e[5:])

# Posição prevista: 24/12 = itens 1-2; 25/12 = 3-7; ... 31/12 = 33-37; 01/01 = 38-42; 03/01 = 48-50
ORDEM = """papai-noel rena
sino aula-quadradinho so-mais-uma escolha-gato galinha
xadrez-piquenique adivinha-sapo capivara desmancha margarida
aula-onde-comeca escolha-tulipa cachorrinho so-uma-linha adivinha-abacaxi
aula-vira girassol mais-fio escolha-xadrez adivinha-abelha
ano-2027 aula-troca-cor panda cafe-croche escolha-coracao
trevo adivinha-foguete aula-fio-escondido coelhinho cofrinho
fogos taca aula-tamanho escolha-cogumelo adivinha-dino
tulipa leva-junto aula-torto adivinha-caranguejo baleia
polvo internet-ensinou aula-primeira-flor escolha-borboleta adivinha-cogumelo
abacate adivinha-joaninha raposa""".split()

SEM_MARGEM = {"xadrez-piquenique", "aula-vira", "aula-troca-cor", "fogos"}


def legenda(fmt, gancho, nome, pergunta, linhas, cores):
    L, A = len(linhas[0]), len(linhas)
    cont = Counter("".join(linhas))
    cs = ", ".join(f"{cores[c]['nome']} ({n})" for c, n in cont.most_common())
    topo = gancho if fmt != "desenho" else f"{gancho} 🧶✨"
    meio = {
        "aula": "Salve pra rever quando for treinar e siga a página: tem aula de crochê curtinha e de graça por aqui. 📚",
        "humor": "Marca aquela amiga crocheteira que é igualzinha! 😂",
        "adivinha": "A resposta aparece no final do vídeo. Comenta seu palpite antes! 👀",
        "escolha": "Comenta o número do seu preferido e manda pra uma amiga escolher também! 💬",
        "desenho": "Salve pra fazer depois e mande pra uma amiga que ama crochê! 💖",
    }[fmt]
    return "\n".join([topo, "", f"👉 {pergunta}", "", meio, "",
                      f"📐 Gráfico: {L} x {A} pontos", f"🎨 Cores: {cs}",
                      "🧶 Como ler: a carreira 1 começa embaixo, da direita pra esquerda, e cada carreira muda de sentido.", "",
                      "Siga @crocheanimado_: gráfico novo todo dia.", "", HASH])


def main():
    assert len(D) == 50 and sorted(ORDEM) == sorted(D), (len(D), set(D) ^ set(ORDEM))
    for k, id_ in enumerate(ORDEM):
        fmt, gancho, nome, fundo, arte, rot, pergunta = D[id_]
        linhas = arte.strip("\n").split("\n")
        assert len({len(l) for l in linhas}) == 1, (id_, [len(l) for l in linhas])
        if id_ not in SEM_MARGEM:
            w = len(linhas[0])
            linhas = ["." * (w + 2)] + ["." + l + "." for l in linhas] + ["." * (w + 2)]
        usados = sorted({c for l in linhas for c in l})
        cores = {c: ({"nome": FUNDOS[fundo][0], "hex": FUNDOS[fundo][1]} if c == "." else
                     {"nome": COR[c][0], "hex": COR[c][1]}) for c in usados}
        rot = rot.replace("{L}", str(len(linhas[0]))).replace("{A}", str(len(linhas)))
        selo, cta = FORMATO[fmt]
        p = {"id": id_, "titulo": f"{nome} de Crochê", "capa": nome, "subtitulo": selo, "formato": fmt, "gancho": gancho,
             "selo": selo, "cta": cta, "fundo": GRADIENTES[k % len(GRADIENTES)], "cores": cores, "linhas": linhas,
             "roteiro": rot, "legenda": legenda(fmt, gancho, nome, pergunta, linhas, cores)}
        if fmt == "escolha":
            f = 10
            p["rotulos"] = [{"x": 0, "y": 0, "t": "1"}, {"x": 2 * f + 1, "y": 0, "t": "2"},
                            {"x": 0, "y": 2 * f + 1, "t": "3"}, {"x": 2 * f + 1, "y": 2 * f + 1, "t": "4"}]
        arq = PADROES / f"{id_}.json"
        if arq.exists():  # mantém a narração já cortada se o roteiro não mudou
            velho = json.loads(arq.read_text(encoding="utf-8"))
            assert velho.get("formato"), f"{id_} já existe no lote anterior"
            if velho.get("roteiro") == rot:
                p.update({c: velho[c] for c in ("audio", "duracaoAudio", "falas") if c in velho})
            elif "audio" in velho:
                print("ATENÇÃO: roteiro mudou depois do áudio:", id_)
        arq.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    (PADROES / "ordem.json").write_text(json.dumps(ORDEM, indent=1), encoding="utf-8")
    todos = sorted(p.stem for p in PADROES.glob("*.json") if p.stem != "ordem")
    imports = "\n".join(f"import p{n} from './{i}.json';" for n, i in enumerate(todos))
    lista = ", ".join(f"p{n} as Padrao" for n in range(len(todos)))
    (PADROES / "index.ts").write_text(
        f"// gerado por scripts/desenhos_lote2.py\nimport {{Padrao}} from '../tipos';\n{imports}\n\n"
        f"export const PADROES: Padrao[] = [{lista}];\n", encoding="utf-8")
    rots = [json.loads((PADROES / f"{i}.json").read_text(encoding="utf-8"))["roteiro"] for i in ORDEM]
    base = RAIZ / "narracao" / f"lote-{LOTE}"
    if not base.with_suffix(".mp3").exists():
        base.with_suffix(".txt").write_text("\n[pause2]\n".join(rots) + "\n", encoding="utf-8")
        (RAIZ / "narracao" / f"lote-{LOTE}.ordem.json").write_text(json.dumps(ORDEM, indent=1), encoding="utf-8")
    n = [len(r.split()) for r in rots]
    print(f"{len(ORDEM)} desenhos | palavras por roteiro: {min(n)}-{max(n)}, total {sum(n)} | {sum(map(len, rots))} caracteres")
    previa(ORDEM)


if __name__ == "__main__":
    main()
