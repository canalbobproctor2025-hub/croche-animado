import React, {useMemo} from 'react';
import {
  AbsoluteFill,
  Audio,
  Sequence,
  staticFile,
  Easing,
  interpolate,
  random,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {loadFont} from '@remotion/google-fonts/Fredoka';
import {Agulha, Ponto} from './Ponto';
import {HANDLE, Padrao} from './tipos';

const {fontFamily} = loadFont('normal', {weights: ['500', '700'], subsets: ['latin']});

export const INTRO = 45; // 1,5 s
export const PREENCHER = 450; // 15 s
export const FINAL = 120; // 4 s
export const DURACAO = INTRO + PREENCHER + FINAL;
export const INICIO_VOZ = 12; // a narração começa em 0,4 s

// Duração do reel: no mínimo 20,5 s; se a narração for longa, cresce para caber inteira + o final.
export const duracaoDe = (p: Padrao) =>
  // formatos novos: acaba junto com a voz (no "adivinha" a resposta só aparece depois que a voz termina)
  p.formato && p.duracaoAudio
    ? INICIO_VOZ + Math.ceil(p.duracaoAudio * 30) + (p.formato === 'adivinha' ? FINAL : 75)
    : p.duracaoAudio ? Math.max(DURACAO, INICIO_VOZ + Math.ceil(p.duracaoAudio * 30) + 75) : DURACAO;

type Celula = {x: number; y: number; ch: string; carreira: number; ponto: number};

// Ordem real de um gráfico de crochê: começa embaixo, carreiras ímpares da direita
// para a esquerda, pares da esquerda para a direita.
export const ordemDosPontos = (linhas: string[]): Celula[] => {
  const H = linhas.length;
  const W = linhas[0].length;
  const ordem: Celula[] = [];
  for (let c = 0; c < H; c++) {
    const y = H - 1 - c;
    for (let i = 0; i < W; i++) {
      const x = c % 2 === 0 ? W - 1 - i : i;
      ordem.push({x, y, ch: linhas[y][x], carreira: c + 1, ponto: i + 1});
    }
  }
  return ordem;
};

const Fundo: React.FC<{cores: string[]}> = ({cores}) => {
  const frame = useCurrentFrame();
  const ang = 135 + frame * 0.4;
  const bolinhas = useMemo(
    () =>
      new Array(22).fill(0).map((_, i) => ({
        x: random(`bx${i}`) * 1080,
        y: random(`by${i}`) * 1920,
        r: 18 + random(`br${i}`) * 50,
        v: 0.4 + random(`bv${i}`) * 1.2,
        cor: cores[i % cores.length],
      })),
    [cores],
  );
  return (
    <AbsoluteFill
      style={{background: `linear-gradient(${ang}deg, ${cores.join(', ')})`}}
    >
      <svg width={1080} height={1920}>
        {bolinhas.map((b, i) => {
          const y = ((b.y - frame * b.v) % 2000 + 2000) % 2000 - 40;
          return (
            <circle
              key={i}
              cx={b.x + Math.sin((frame + i * 20) / 25) * 20}
              cy={y}
              r={b.r}
              fill="white"
              opacity={0.16}
            />
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

const Confete: React.FC<{inicio: number}> = ({inicio}) => {
  const frame = useCurrentFrame();
  const t = frame - inicio;
  if (t < 0) return null;
  const cores = ['#FF2E93', '#00D1FF', '#FFE600', '#7B2FF7', '#00E676', '#FF7A00'];
  return (
    <AbsoluteFill>
      <svg width={1080} height={1920}>
        {new Array(90).fill(0).map((_, i) => {
          const x0 = 540 + (random(`cx${i}`) - 0.5) * 300;
          const vx = (random(`vx${i}`) - 0.5) * 34;
          const vy = -30 - random(`vy${i}`) * 30;
          const x = x0 + vx * t;
          const y = 1100 + vy * t + 0.9 * t * t;
          const rot = t * (8 + random(`r${i}`) * 12);
          return (
            <rect
              key={i}
              x={x}
              y={y}
              width={22}
              height={12}
              rx={3}
              fill={cores[i % cores.length]}
              transform={`rotate(${rot} ${x + 11} ${y + 6})`}
            />
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

export const GraficoPontoAPonto: React.FC<Padrao> = (p) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const PREENCHER = durationInFrames - INTRO - FINAL;
  const H = p.linhas.length;
  const W = p.linhas[0].length;
  const ordem = useMemo(() => ordemDosPontos(p.linhas), [p.linhas]);
  const n = ordem.length;
  const porPonto = PREENCHER / n;

  // tamanho da grade
  const s = Math.floor(Math.min(860 / W, 960 / H));
  const gw = s * W;
  const gh = s * H;
  const cardPad = 56;
  const cardW = gw + cardPad * 2;
  const cardH = gh + cardPad * 2;
  const cardX = (1080 - cardW) / 2;
  const cardY = 470;

  const progresso = (frame - INTRO) / porPonto; // em pontos
  const feitos = Math.max(0, Math.min(n, Math.floor(progresso) + 1));
  const atualIdx = Math.max(0, Math.min(n - 1, Math.floor(progresso)));
  const atual = ordem[atualIdx];
  const terminou = frame >= INTRO + PREENCHER;
  const novo = Boolean(p.formato);
  const adivinha = p.formato === 'adivinha';
  // formatos novos: o resultado pronto aparece no começo e se desfaz antes da agulha entrar
  const previa = novo && !adivinha && frame < INTRO;
  const tempoVoz = (frame - INICIO_VOZ) / fps;
  const fala = p.falas?.find((f, i) => tempoVoz >= f.a && tempoVoz < (p.falas?.[i + 1]?.a ?? f.b + 0.4));
  const inicioFinal = INTRO + PREENCHER;

  // posição suave da agulha
  const prox = ordem[Math.min(n - 1, atualIdx + 1)];
  const frac = Math.max(0, Math.min(1, progresso - Math.floor(progresso)));
  const ax = (atual.x + (prox.x - atual.x) * frac) * s + s * 0.5;
  const ay = (atual.y + (prox.y - atual.y) * frac) * s + s * 0.5;

  // contagem por cor (legenda)
  const contagem: Record<string, {total: number; feito: number}> = {};
  ordem.forEach((c, i) => {
    contagem[c.ch] ??= {total: 0, feito: 0};
    contagem[c.ch].total++;
    if (i < feitos) contagem[c.ch].feito++;
  });

  const entradaTitulo = novo ? 1 : spring({frame, fps, config: {damping: 10, mass: 0.7}});
  const entradaCard = novo ? 1 : spring({frame: frame - 12, fps, config: {damping: 13}});
  const pulso = terminou
    ? 1 + 0.05 * spring({frame: frame - inicioFinal, fps, config: {damping: 6}})
    : 1;
  const finalTexto = spring({frame: frame - inicioFinal - 8, fps, config: {damping: 9}});

  return (
    <AbsoluteFill style={{fontFamily}}>
      <Fundo cores={p.fundo} />
      {p.audio && (
        <Sequence from={INICIO_VOZ}>
          <Audio src={staticFile(p.audio)} volume={1} />
        </Sequence>
      )}
      <Audio
        src={staticFile('musica.wav')}
        loop
        volume={(f) =>
          interpolate(f, [0, 10, durationInFrames - 30, durationInFrames], [0, 1, 1, 0].map((v) => v * (p.audio ? 0.22 : 0.8)), {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
          })
        }
      />

      {/* Gancho + legenda da narração (formatos novos) */}
      {novo && (
        <>
          <div
            style={{
              position: 'absolute',
              top: 80,
              height: 176,
              left: 50,
              right: 50,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              textAlign: 'center',
              fontSize: (p.gancho ?? '').length > 22 || (terminou && adivinha) ? 76 : 88,
              fontWeight: 700,
              lineHeight: 1.06,
              color: 'white',
              textShadow: '0 5px 0 rgba(0,0,0,0.3), 0 12px 30px rgba(0,0,0,0.3)',
              transform: `scale(${1 + 0.05 * Math.max(0, 1 - frame / 12)})`,
              textWrap: 'balance',
            }}
          >
            {adivinha && terminou ? `Era: ${p.capa}!` : p.gancho}
          </div>
          {fala && (
            <div style={{position: 'absolute', top: 272, width: '100%', textAlign: 'center'}}>
              <span
                style={{
                  display: 'inline-block',
                  padding: '10px 32px',
                  borderRadius: 24,
                  background: '#FFE600',
                  color: '#2B1140',
                  fontSize: 46,
                  fontWeight: 700,
                  whiteSpace: 'nowrap',
                  boxShadow: '0 7px 0 rgba(0,0,0,0.2)',
                }}
              >
                {fala.t}
              </span>
            </div>
          )}
        </>
      )}

      {/* Título */}
      {!novo && (
      <div
        style={{
          position: 'absolute',
          top: 110,
          width: '100%',
          textAlign: 'center',
          transform: `translateY(${(1 - entradaTitulo) * -300}px) rotate(${(1 - entradaTitulo) * -8}deg)`,
        }}
      >
        <div
          style={{
            fontSize: Math.min(92, Math.floor(1500 / (p.capa ?? p.titulo).length)),
            fontWeight: 700,
            color: 'white',
            lineHeight: 1.05,
            whiteSpace: 'nowrap',
            textShadow: '0 6px 0 rgba(0,0,0,0.25), 0 12px 30px rgba(0,0,0,0.25)',
            WebkitTextStroke: '3px rgba(0,0,0,0.15)',
          }}
        >
          {p.capa ?? p.titulo}
        </div>
        <div
          style={{
            display: 'inline-block',
            marginTop: 20,
            padding: '10px 34px',
            borderRadius: 999,
            background: 'white',
            color: '#7B2FF7',
            fontSize: 44,
            fontWeight: 700,
            boxShadow: '0 8px 0 rgba(0,0,0,0.15)',
          }}
        >
          {p.subtitulo}
        </div>
      </div>
      )}

      {/* Contadores */}
      <div
        style={{
          position: 'absolute',
          top: 375,
          width: '100%',
          display: 'flex',
          justifyContent: 'center',
          gap: 24,
          opacity: interpolate(frame, [INTRO - 15, INTRO], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}),
        }}
      >
        {[
          `Carreira ${terminou ? H : atual.carreira}/${H}`,
          `Ponto ${terminou ? n : feitos}/${n}`,
        ].map((t) => (
          <div
            key={t}
            style={{
              padding: '12px 30px',
              borderRadius: 999,
              background: 'rgba(0,0,0,0.35)',
              color: 'white',
              fontSize: 42,
              fontWeight: 700,
            }}
          >
            {t}
          </div>
        ))}
      </div>

      {/* Cartão com o gráfico */}
      <div
        style={{
          position: 'absolute',
          left: cardX,
          top: cardY,
          width: cardW,
          height: cardH,
          borderRadius: 48,
          background: '#FFFDF7',
          boxShadow: '0 18px 0 rgba(0,0,0,0.18), 0 30px 60px rgba(0,0,0,0.25)',
          transform: `scale(${entradaCard * pulso})`,
        }}
      >
        <svg width={cardW} height={cardH} style={{overflow: 'visible'}}>
          <g transform={`translate(${cardPad} ${cardPad})`}>
            {/* destaque da carreira atual */}
            {!terminou && frame >= INTRO && (
              <rect x={-8} y={atual.y * s - 4} width={gw + 16} height={s + 8} rx={14} fill="#FFE600" opacity={0.45} />
            )}
            {/* grade vazia */}
            {p.linhas.map((linha, y) =>
              linha.split('').map((_, x) => (
                <rect
                  key={`g${x}-${y}`}
                  x={x * s + s * 0.08}
                  y={y * s + s * 0.08}
                  width={s * 0.84}
                  height={s * 0.84}
                  rx={s * 0.2}
                  fill="rgba(0,0,0,0.04)"
                  stroke="rgba(0,0,0,0.10)"
                  strokeWidth={1.5}
                />
              )),
            )}
            {/* números das carreiras, como nos gráficos de verdade */}
            {new Array(H).fill(0).map((_, c) => {
              const y = H - 1 - c;
              const direita = c % 2 === 0;
              return (
                <text
                  key={`n${c}`}
                  x={direita ? gw + 26 : -26}
                  y={y * s + s * 0.66}
                  fontSize={Math.max(16, s * 0.42)}
                  fontWeight={700}
                  textAnchor="middle"
                  fill={c + 1 === atual.carreira && !terminou ? '#FF2E93' : '#9a8f86'}
                  fontFamily={fontFamily}
                >
                  {c + 1}
                </text>
              );
            })}
            {/* resultado pronto, mostrado no começo */}
            {previa &&
              ordem.map((c, i) => (
                <Ponto
                  key={`r${i}`}
                  x={c.x * s}
                  y={c.y * s}
                  s={s}
                  hex={p.cores[c.ch].hex}
                  escala={interpolate(frame, [26 + (c.y / H) * 10, 34 + (c.y / H) * 10], [1, 0], {
                    extrapolateLeft: 'clamp',
                    extrapolateRight: 'clamp',
                  })}
                />
              ))}
            {adivinha && frame < INTRO + 30 && (
              <text
                x={gw / 2}
                y={gh / 2}
                textAnchor="middle"
                dominantBaseline="central"
                fontSize={Math.min(gw, gh) * 0.8 * (1 + 0.04 * Math.sin(frame / 4))}
                fontWeight={700}
                fill="#FF2E93"
                fontFamily={fontFamily}
                opacity={interpolate(frame, [INTRO + 10, INTRO + 30], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}
              >
                ?
              </text>
            )}
            {/* pontos feitos */}
            {ordem.slice(0, frame < INTRO && novo ? 0 : feitos).map((c, i) => {
              const ini = INTRO + i * porPonto;
              const esc = interpolate(frame, [ini, ini + 7], [0, 1], {
                extrapolateLeft: 'clamp',
                extrapolateRight: 'clamp',
                easing: Easing.out(Easing.back(2.2)),
              });
              return <Ponto key={i} x={c.x * s} y={c.y * s} s={s} hex={p.cores[c.ch].hex} escala={esc} />;
            })}
            {p.rotulos?.map((r) => (
              <g key={r.t}>
                <circle cx={r.x * s} cy={r.y * s} r={44} fill="#FF2E93" stroke="white" strokeWidth={7} />
                <text x={r.x * s} y={r.y * s + 2} textAnchor="middle" dominantBaseline="central" fontSize={56} fontWeight={700} fill="white" fontFamily={fontFamily}>
                  {r.t}
                </text>
              </g>
            ))}
            {/* agulha */}
            {!terminou && frame >= INTRO && (
              <Agulha x={ax + s * 0.25} y={ay + s * 0.1} s={s} angulo={28 + Math.sin(frame / 2.2) * 8} />
            )}
          </g>
        </svg>
      </div>

      {/* Legenda de cores */}
      <div
        style={{
          position: 'absolute',
          top: cardY + cardH + 40,
          width: '100%',
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          gap: novo ? 12 : 18,
          padding: '0 60px',
          opacity: novo && terminou ? 0 : entradaCard,
        }}
      >
        {Object.entries(contagem).map(([ch, v]) => (
          <div
            key={ch}
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: 14,
              padding: novo ? '6px 20px 6px 8px' : '10px 24px 10px 12px',
              borderRadius: 999,
              background: 'rgba(255,255,255,0.92)',
              fontSize: novo ? 28 : 34,
              fontWeight: 700,
              color: '#3b2a4d',
              outline: atual.ch === ch && !terminou ? '5px solid #FFE600' : 'none',
            }}
          >
            <div style={{width: novo ? 36 : 46, height: novo ? 36 : 46, borderRadius: 999, background: p.cores[ch].hex, border: '3px solid rgba(0,0,0,0.15)'}} />
            {p.cores[ch].nome} · {v.feito}
          </div>
        ))}
      </div>

      {/* Final */}
      <Confete inicio={inicioFinal} />
      {terminou && (
        <div
          style={{
            position: 'absolute',
            top: 1560,
            width: '100%',
            textAlign: 'center',
            transform: `scale(${finalTexto})`,
          }}
        >
          <div
            style={{
              display: 'inline-block',
              padding: '22px 50px',
              borderRadius: 40,
              background: '#FF2E93',
              color: 'white',
              fontSize: novo ? 52 : 60,
              whiteSpace: 'nowrap',
              fontWeight: 700,
              boxShadow: '0 10px 0 #B0005F',
            }}
          >
            {p.cta ?? 'Salve pra fazer depois! 💖'}
          </div>
        </div>
      )}

      {/* Assinatura */}
      <div
        style={{
          position: 'absolute',
          bottom: 70,
          width: '100%',
          textAlign: 'center',
          color: 'white',
          fontSize: 40,
          fontWeight: 700,
          textShadow: '0 3px 0 rgba(0,0,0,0.25)',
        }}
      >
        🧶 {HANDLE}
      </div>
    </AbsoluteFill>
  );
};
