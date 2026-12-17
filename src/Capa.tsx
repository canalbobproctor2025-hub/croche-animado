import React from 'react';
import {AbsoluteFill} from 'remotion';
import {loadFont} from '@remotion/google-fonts/Fredoka';
import {Ponto} from './Ponto';
import {HANDLE, Padrao} from './tipos';

const {fontFamily} = loadFont('normal', {weights: ['700'], subsets: ['latin']});

// Capa 1080x1920. O grid do perfil mostra só o miolo 3:4 (y 240–1680): tudo importante fica ali.
export const Capa: React.FC<Padrao> = (p) => {
  const H = p.linhas.length;
  const W = p.linhas[0].length;
  const s = Math.floor(Math.min(820 / W, 760 / H));
  const gw = s * W;
  const gh = s * H;
  const pad = 36;
  const adivinha = p.formato === 'adivinha';
  const titulo = adivinha ? 'O que é?' : p.capa ?? p.titulo;
  const raio = Math.ceil(H * 0.45);
  return (
    <AbsoluteFill style={{fontFamily, background: `linear-gradient(160deg, ${p.fundo.join(', ')})`}}>
      <div style={{position: 'absolute', top: 280, width: '100%', textAlign: 'center'}}>
        <div
          style={{
            display: 'inline-block',
            padding: '12px 36px',
            borderRadius: 999,
            background: 'white',
            color: '#7B2FF7',
            fontSize: 46,
            fontWeight: 700,
            boxShadow: '0 8px 0 rgba(0,0,0,0.15)',
          }}
        >
          {p.selo ?? '🧶 GRÁFICO PONTO A PONTO'}
        </div>
        <div
          style={{
            marginTop: 26,
            fontSize: p.formato && titulo.length > 15 ? 92 : titulo.length > 12 ? 120 : 150,
            lineHeight: 1,
            fontWeight: 700,
            color: 'white',
            textShadow: '0 8px 0 rgba(0,0,0,0.25), 0 16px 40px rgba(0,0,0,0.25)',
            padding: '0 40px',
          }}
        >
          {titulo}
        </div>
      </div>
      <div
        style={{
          position: 'absolute',
          left: (1080 - gw - pad * 2) / 2,
          top: 600 + (1060 - gh - pad * 2) / 2,
          width: gw + pad * 2,
          height: gh + pad * 2,
          borderRadius: 44,
          background: '#FFFDF7',
          boxShadow: '0 16px 0 rgba(0,0,0,0.18), 0 30px 60px rgba(0,0,0,0.25)',
          transform: 'rotate(-2deg)',
        }}
      >
        <svg width={gw + pad * 2} height={gh + pad * 2}>
          <g transform={`translate(${pad} ${pad})`}>
            {p.linhas.map((linha, y) =>
              linha.split('').map((ch, x) => (
                <Ponto key={`${x}-${y}`} x={x * s} y={y * s} s={s} hex={p.cores[ch].hex} />
              )),
            )}
            {/* adivinha: esconde a parte de cima para não entregar a resposta */}
            {adivinha && (
              <>
                <rect x={-10} y={-10} width={gw + 20} height={s * (H - raio) + 10} rx={20} fill="#7B2FF7" />
                <text x={gw / 2} y={(s * (H - raio)) / 2} textAnchor="middle" dominantBaseline="central" fontSize={s * (H - raio) * 0.8} fontWeight={700} fill="#FFE600" fontFamily={fontFamily}>
                  ?
                </text>
              </>
            )}
            {p.rotulos?.map((r) => (
              <g key={r.t}>
                <circle cx={r.x * s} cy={r.y * s} r={44} fill="#FF2E93" stroke="white" strokeWidth={7} />
                <text x={r.x * s} y={r.y * s + 2} textAnchor="middle" dominantBaseline="central" fontSize={56} fontWeight={700} fill="white" fontFamily={fontFamily}>
                  {r.t}
                </text>
              </g>
            ))}
          </g>
        </svg>
      </div>
      <div
        style={{
          position: 'absolute',
          top: 1730,
          width: '100%',
          textAlign: 'center',
          color: 'white',
          fontSize: 44,
          fontWeight: 700,
          textShadow: '0 3px 0 rgba(0,0,0,0.25)',
        }}
      >
        {HANDLE}
      </div>
    </AbsoluteFill>
  );
};
