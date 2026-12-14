import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Agulha, Ponto} from './Ponto';

// Foto de perfil: coração arco-íris feito de pontos de crochê.
// Tudo importante fica dentro do círculo central (o Instagram corta em círculo).
const CORACAO = [
  '.xx...xx.',
  'xxxx.xxxx',
  'xxxxxxxxx',
  'xxxxxxxxx',
  '.xxxxxxx.',
  '..xxxxx..',
  '...xxx...',
  '....x....',
];
const ARCO_IRIS = ['#FF2E93', '#FF4D4D', '#FF7A00', '#FFC400', '#00E676', '#00D1FF', '#3D7BFF', '#7B2FF7'];

export const FotoPerfil: React.FC = () => {
  const s = 74;
  const W = CORACAO[0].length;
  const H = CORACAO.length;
  const ox = (1080 - W * s) / 2;
  const oy = (1080 - H * s) / 2 - 10;
  return (
    <AbsoluteFill
      style={{background: 'radial-gradient(circle at 30% 25%, #FFC400 0%, #FF7A00 35%, #FF2E93 70%, #B5179E 100%)'}}
    >
      <svg width={1080} height={1080}>
        {/* argolas de lã ao redor */}
        <circle cx={540} cy={540} r={470} fill="none" stroke="rgba(255,255,255,0.35)" strokeWidth={14} strokeDasharray="34 22" />
        <circle cx={540} cy={540} r={420} fill="#FFFDF7" />
        <circle cx={540} cy={540} r={420} fill="none" stroke="rgba(0,0,0,0.08)" strokeWidth={10} />
        {CORACAO.map((linha, y) =>
          linha.split('').map((ch, x) =>
            ch === 'x' ? <Ponto key={`${x}-${y}`} x={ox + x * s} y={oy + y * s} s={s} hex={ARCO_IRIS[y]} /> : null,
          ),
        )}
        <Agulha x={ox + W * s - 40} y={oy + H * s - 60} s={62} angulo={40} />
      </svg>
    </AbsoluteFill>
  );
};
