import React from 'react';
import {Composition, Still} from 'remotion';
import {DURACAO, GraficoPontoAPonto, duracaoDe} from './GraficoPontoAPonto';
import {FotoPerfil} from './FotoPerfil';
import {Capa} from './Capa';
import {PADROES} from './padroes';

export const RemotionRoot: React.FC = () => (
  <>
    {PADROES.map((p) => (
      <Composition
        key={p.id}
        id={`Reel-${p.id}`}
        component={GraficoPontoAPonto}
        durationInFrames={DURACAO}
        fps={30}
        width={1080}
        height={1920}
        defaultProps={p}
        calculateMetadata={({props}) => ({durationInFrames: duracaoDe(props)})}
      />
    ))}
    {PADROES.map((p) => (
      <Still key={`c${p.id}`} id={`Capa-${p.id}`} component={Capa} width={1080} height={1920} defaultProps={p} />
    ))}
    <Still id="FotoPerfil" component={FotoPerfil} width={1080} height={1080} />
  </>
);
