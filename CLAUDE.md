# Projeto: Crochê Animado (Instagram @crocheanimado_)

- Página de Instagram "Crochê Animado — Crochê Passo a Passo: artesanato" → @crocheanimado_ (conta profissional, Criador de conteúdo digital).
- Página do Facebook ligada: "Crochê Animado" (facebook.com/crocheanimado), criada em 2026-12-14.
- Conteúdo: reels de gráfico de crochê se formando ponto a ponto, feitos em Remotion, cores vivas e chamativas.
- Meta: 5 reels/dia, todos os dias, postados automaticamente via Instagram Graph API (rodando no GitHub Actions).
- Formato: 1080x1920, 30 fps, ~20 s. Padrões descritos em JSON (`src/padroes/*.json`) → um template gera todos os vídeos.
- Música: trilha própria gerada por `scripts/gerar_musica.py` → `public/musica.wav` (livre de direitos). Narração (se usar): Dark Planner (cota de 50/dia compartilhada com outros canais).
- Segredos (token do Instagram, chave do app) ficam em `.env`, nunca no código nem publicados.

## Como produzir
- Novo desenho: criar `src/padroes/<id>.json` (campos: id, titulo, capa, subtitulo, fundo, cores, linhas; legenda opcional) e importar em `src/padroes/index.ts`.
- Fila: `node scripts/gerar_fila.mjs <lote> [ids...]` → `postagem/fila/<lote>/NN-id.mp4/.png/.txt` (vídeo, capa, legenda).
- Subir para a nuvem: `python scripts/postar_ig.py nuvem` → commit + push de `postagem/nuvem.json`.
- Prévia: `npm run estudio`. Foto de perfil: composição `FotoPerfil`.

## Postagem automática (skill /instagram-nuvem)
- App da Meta reaproveitado: "Airfryer Todo Dia Publicador" (id 1667018381777844). Mesmo FB_APP_ID/FB_APP_SECRET no `.env`.
- Token da Página (tipo PAGE, não expira) + IG_USER_ID no `.env`; no GitHub como segredos IG_TOKEN e IG_USER_ID.
- Ao gerar token novo no Explorer, NUNCA desmarcar as outras Páginas (Airfryer etc.), senão os tokens delas caem.
- Repositório privado no GitHub: canalbobproctor2025-hub/croche-animado. Workflow `.github/workflows/postar.yml`, 08h/11h30/14h/18h/21h (Brasília).
- Testar sem postar: `gh workflow run postar.yml -f acao=verificar` / `-f acao=simular`.
- Registro: `postagem/postados.json` e `postagem/log.txt` (o robô faz commit; dar `git pull` antes de mexer).
- Plano completo: ver PLANO.md.
