import React from 'react';

// Um ponto de crochê (ponto baixo) desenhado como um "V" de lã sobre a cor base.
export const Ponto: React.FC<{
  x: number;
  y: number;
  s: number;
  hex: string;
  escala?: number;
}> = ({x, y, s, hex, escala = 1}) => {
  const cx = x + s / 2;
  const cy = y + s / 2;
  return (
    <g transform={`translate(${cx} ${cy}) scale(${escala}) translate(${-cx} ${-cy})`}>
      <rect
        x={x + s * 0.04}
        y={y + s * 0.04}
        width={s * 0.92}
        height={s * 0.92}
        rx={s * 0.22}
        fill={hex}
      />
      <ellipse
        cx={x + s * 0.34}
        cy={y + s * 0.5}
        rx={s * 0.17}
        ry={s * 0.34}
        transform={`rotate(-28 ${x + s * 0.34} ${y + s * 0.5})`}
        fill="rgba(255,255,255,0.28)"
        stroke="rgba(0,0,0,0.18)"
        strokeWidth={s * 0.04}
      />
      <ellipse
        cx={x + s * 0.66}
        cy={y + s * 0.5}
        rx={s * 0.17}
        ry={s * 0.34}
        transform={`rotate(28 ${x + s * 0.66} ${y + s * 0.5})`}
        fill="rgba(255,255,255,0.28)"
        stroke="rgba(0,0,0,0.18)"
        strokeWidth={s * 0.04}
      />
    </g>
  );
};

// Agulha de crochê estilizada
export const Agulha: React.FC<{x: number; y: number; s: number; angulo: number}> = ({
  x,
  y,
  s,
  angulo,
}) => {
  const L = s * 4.2;
  return (
    <g transform={`translate(${x} ${y}) rotate(${angulo})`}>
      <rect x={-s * 0.13} y={-L} width={s * 0.26} height={L} rx={s * 0.13} fill="#FFD23F" stroke="#B8860B" strokeWidth={s * 0.05} />
      <rect x={-s * 0.2} y={-L * 0.62} width={s * 0.4} height={L * 0.36} rx={s * 0.12} fill="#7B2FF7" />
      <path
        d={`M ${-s * 0.13} ${-s * 0.1} Q ${-s * 0.32} ${s * 0.25} ${s * 0.05} ${s * 0.22} L ${s * 0.13} ${-s * 0.1} Z`}
        fill="#FFD23F"
        stroke="#B8860B"
        strokeWidth={s * 0.05}
      />
    </g>
  );
};
