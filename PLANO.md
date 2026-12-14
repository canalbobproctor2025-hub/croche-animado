# Crochê Animado — Plano do projeto

**Página:** Crochê Animado · *Crochê Passo a Passo: artesanato*
**Formato:** Reels verticais (1080×1920, 30 fps, 15–30 s) — gráfico de crochê se formando ponto a ponto
**Volume:** 5 reels/dia, todos os dias, postados automaticamente
**Produção:** 100% Claude Code + Remotion (React), cores vivas e chamativas

---

## Fase 1 — Conta e acesso à API (você faz, ~1 dia)
1. Criar a conta do Instagram (sugestões de @: `@croche.animado`, `@crocheanimado`, `@croche.passoapasso`).
2. Mudar para **conta profissional** (Criador de conteúdo ou Empresa).
3. Criar uma **Página do Facebook** e vincular ao Instagram (obrigatório para a API).
4. Em developers.facebook.com: criar um App, adicionar o produto **Instagram** e pedir as permissões
   `instagram_basic` e `instagram_content_publish`.
5. Gerar um **token de longa duração** e guardar num arquivo `.env` desta pasta (nunca publicar).

## Fase 2 — Motor de vídeo Remotion (Claude Code faz)
1. Instalar Node.js LTS (se ainda não tiver) e criar o projeto Remotion nesta pasta.
2. Composição principal `GraficoPontoAPonto`:
   - grade de quadradinhos (gráfico/“chart” de crochê) que se preenche ponto a ponto;
   - agulha/cursor animado andando pela carreira, contador de carreira e de pontos;
   - final: revelação do desenho completo + chamada “Salve para fazer depois 💛”.
3. Padrões em **JSON** (matriz de cores) → um único template gera infinitos vídeos.
4. Paleta viva: rosa choque, turquesa, amarelo-limão, laranja, roxo, verde-neon, fundo contrastante.
5. Variações de layout para não ficar repetitivo: granny square, amigurumi (pixel), letras/nomes,
   corações, flores, frutas, animais, padrões de tapete, datas comemorativas.
6. Trilha sonora **livre de direitos** (a API não permite usar músicas do Instagram).

## Fase 3 — Fábrica de conteúdo
- Claude Code gera um **lote semanal**: 35 padrões novos (JSON) + legenda + hashtags para cada um.
- Script `render` gera os 35 MP4 de uma vez.
- Pasta `fila/` com os vídeos prontos + `fila.json` com data/hora de cada post.

## Fase 4 — Postagem automática
- A API de publicação do Instagram exige que o vídeo esteja numa **URL pública**:
  usar um armazenamento (Cloudflare R2 ou Amazon S3, ambos baratos/gratuitos nesse volume).
- Script `postar`: pega o próximo vídeo da fila → envia para o armazenamento →
  cria o container de Reel na API → publica → marca como postado.
- Agendar 5 horários/dia (ex.: 08h, 11h, 14h, 18h, 21h) pelo **Agendador de Tarefas do Windows**
  (PC precisa estar ligado) ou pelo **GitHub Actions** (roda na nuvem, PC pode ficar desligado — recomendado).

## Fase 5 — Crescimento e ajustes
- Começar com 1–2 reels/dia nas primeiras 1–2 semanas e subir para 5 (conta nova postando
  muito via automação pode ter alcance limitado).
- Medir retenção/salvamentos pela API de insights e deixar o Claude ajustar temas e duração.
- Fixar 3 reels no perfil, bio com “Gráficos de crochê animados todo dia 🧶”.

---

## Status (2026-12-14)
- [x] Conta profissional @crocheanimado_ + Página do Facebook "Crochê Animado" ligada.
- [x] Motor Remotion (reel ponto a ponto, capa, foto de perfil, música própria).
- [x] Postagem na nuvem (GitHub Actions, repo privado croche-animado), testada com verificar/simular/status.
- [ ] Criar muitos desenhos (5 por dia = 35 por semana) e subir em lotes.
- Obs.: a hospedagem dos vídeos é o Release do GitHub (não precisa de R2/S3).
