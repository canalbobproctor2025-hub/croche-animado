# Projeto: Crochê Animado (Instagram @crocheanimado_)

- Página de Instagram "Crochê Animado — Crochê Passo a Passo: artesanato" → @crocheanimado_ (conta profissional, Criador de conteúdo digital).
- Página do Facebook ligada: "Crochê Animado" (facebook.com/crocheanimado), criada em 2026-12-14.
- Conteúdo: reels de gráfico de crochê se formando ponto a ponto, feitos em Remotion, cores vivas e chamativas.
- Meta: 5 reels/dia, todos os dias, postados automaticamente via Instagram Graph API (rodando no GitHub Actions).
- Formato: 1080x1920, 30 fps, ~20 s. Padrões descritos em JSON (`src/padroes/*.json`) → um template gera todos os vídeos.
- Música: trilha própria gerada por `scripts/gerar_musica.py` → `public/musica.wav` (livre de direitos). Narração (se usar): Dark Planner (cota de 50/dia compartilhada com outros canais).
- Segredos (token do Instagram, chave do app) ficam em `.env`, nunca no código nem publicados.

## Lote narrado (1 áudio do Dark Planner por lote)
- Voz Dark Planner: `b329c6e6-db17-4fdb-b31b-d219babfa3df` "Raquel - Expressive and Energetic" (pt-BR).
- `python scripts/desenhos.py` → gera os JSON (com roteiro), `src/padroes/ordem.json` (ordem de postagem) e `out/previa.png`.
- Junta os roteiros com `[pause2]` entre eles em `narracao/lote-<data>.txt` (+ `.ordem.json`) e gera UM áudio:
  `python darkplanner.py gerar narracao/lote-<data>.txt narracao/lote-<data>.mp3 <voz> --srt` (gasta 1 da cota).
- `python scripts/cortar_narracao.py narracao/lote-<data>.mp3` → corta nas pausas longas (tem que dar exatamente
  roteiros-1), confere o texto de cada trecho com a legenda e grava `public/narracao/<id>.mp3` + duração no JSON.
- `node scripts/gerar_fila.mjs <lote>` renderiza na ordem de `ordem.json`. O reel dura no mínimo 20,5 s e cresce com a narração.
- Lote 1 (2026-12-14): 50 desenhos (24 ícones, 14 padrões, 12 letras), Natal primeiro.

## Lote 2 (2026-12-16): 50 reels em 5 formatos modelados nos virais
- Pesquisa em `PESQUISA-VIRAIS.md`. Formatos (`formato` no JSON): aula, humor, adivinha, escolha, desenho.
- `python scripts/desenhos_lote2.py` gera os JSON, `ordem.json` (só do lote) e o texto único em `narracao/`. Modelo para os próximos lotes.
- Formatos novos: `gancho` na tela desde o 1º quadro, resultado pronto no começo, legenda sincronizada (`falas`, gravada pelo cortador),
  duração = narração + ~3 s. No "adivinha" a capa e a legenda do post não entregam a resposta.
- Não rodar `scripts/desenhos.py` de novo: ele sobrescreve os JSON do lote 1 e a `ordem.json`.

## Como produzir
- Novo desenho: criar `src/padroes/<id>.json` (campos: id, titulo, capa, subtitulo, fundo, cores, linhas; legenda opcional) e importar em `src/padroes/index.ts`.
- Fila: `node scripts/gerar_fila.mjs <lote> [ids...]` → `postagem/fila/<lote>/NN-id.mp4/.png/.txt` (vídeo, capa, legenda).
- Subir para a nuvem: `python scripts/postar_ig.py nuvem` → commit + push de `postagem/nuvem.json`.
- Prévia: `npm run estudio`. Foto de perfil: composição `FotoPerfil`.

## Postagem automática (skill /instagram-nuvem)
- App da Meta reaproveitado: "Airfryer Todo Dia Publicador" (id 1667018381777844). Mesmo FB_APP_ID/FB_APP_SECRET no `.env`.
- Token da Página (tipo PAGE, não expira) + IG_USER_ID no `.env`; no GitHub como segredos IG_TOKEN e IG_USER_ID.
- Ao gerar token novo no Explorer, NUNCA desmarcar as outras Páginas (Airfryer etc.), senão os tokens delas caem.
- Repositório PÚBLICO no GitHub (o relógio precisa dos minutos grátis): canalbobproctor2025-hub/croche-animado. Nunca commitar segredo.
- Quem posta é o relógio (`relogio.yml` + `scripts/relogio.py`): fica acordado ~5h30, posta às 08h/11h30/14h/18h/21h (Brasília) e se religa.
  Os crons do GitHub atrasam/pulam, não servem. `agendado`: máximo 5/dia, recupera atraso no mesmo dia, 60 min entre posts.
  Horários em `HORARIOS` no `postar_ig.py`. `postar.yml` é só manual, e `postar` ignora essa regra.
- Testar sem postar: `gh workflow run postar.yml -f acao=verificar` / `-f acao=simular`.
- Registro: `postagem/postados.json` e `postagem/log.txt` (o robô faz commit; dar `git pull` antes de mexer).
- Plano completo: ver PLANO.md.
