export type Cor = {nome: string; hex: string};

export type Padrao = {
  id: string;
  titulo: string;
  // título curto da capa (opcional; senão usa o título)
  capa?: string;
  // legenda do post (opcional; senão é montada automaticamente)
  legenda?: string;
  subtitulo: string;
  // cores do fundo animado (gradiente)
  fundo: string[];
  // cada caractere das linhas aponta para uma cor
  cores: Record<string, Cor>;
  // narração (arquivo em public/) e sua duração em segundos
  audio?: string;
  duracaoAudio?: number;
  roteiro?: string;
  // linhas do gráfico, de cima para baixo (a carreira 1 é a última linha)
  linhas: string[];
};

export const HANDLE = '@crocheanimado_';
