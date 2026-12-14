// Renderiza reels + capas + legendas para a fila de postagem.
// Uso: node scripts/gerar_fila.mjs [lote] [id1 id2 ...]
//   lote: nome da pasta/Release (padrão: data de hoje, ex. 2026-12-12)
//   ids : padrões de src/padroes/*.json (padrão: a ordem de src/padroes/ordem.json)
import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const RAIZ = path.resolve(import.meta.dirname, '..');
const PADROES = path.join(RAIZ, 'src', 'padroes');
const HANDLE = '@crocheanimado_';
const HASHTAGS =
  '#croche #crochê #crochet #graficodecroche #crochepassoapasso #artesanato #feitoamao ' +
  '#tapestrycrochet #pixelcrochet #amocroche #crochebrasil #crocheteria';

const [loteArg, ...idsArg] = process.argv.slice(2);
const lote = loteArg || new Date().toISOString().slice(0, 10);
const ordemArq = path.join(PADROES, 'ordem.json');
const todos = fs.existsSync(ordemArq)
  ? JSON.parse(fs.readFileSync(ordemArq, 'utf-8'))
  : fs.readdirSync(PADROES).filter((f) => f.endsWith('.json')).map((f) => f.replace('.json', '')).sort();
const ids = idsArg.length ? idsArg : todos;

const legendaDe = (p) => {
  if (p.legenda) return p.legenda;
  const cont = {};
  for (const l of p.linhas) for (const ch of l) cont[ch] = (cont[ch] || 0) + 1;
  const cores = Object.entries(cont)
    .sort((a, b) => b[1] - a[1])
    .map(([ch, n]) => `${p.cores[ch].nome} (${n})`)
    .join(', ');
  return [
    `${p.titulo} 🧶✨`,
    '',
    'Gráfico de crochê ponto a ponto pra você fazer em casa! A carreira 1 começa embaixo, da direita para a esquerda, e cada carreira muda de sentido.',
    '',
    `📐 Tamanho: ${p.linhas[0].length} x ${p.linhas.length} pontos`,
    `🎨 Cores: ${cores}`,
    '',
    '💖 Salve pra fazer depois e mande pra uma amiga que ama crochê!',
    `👉 Siga ${HANDLE}: gráfico novo todo dia.`,
    '',
    HASHTAGS,
  ].join('\n');
};

const pasta = path.join(RAIZ, 'postagem', 'fila', lote);
fs.mkdirSync(pasta, {recursive: true});
const jaTem = fs.readdirSync(pasta).filter((f) => f.endsWith('.mp4')).length;

console.log(`Empacotando o projeto... (${ids.length} padrões → postagem/fila/${lote})`);
const serveUrl = await bundle({entryPoint: path.join(RAIZ, 'src', 'index.ts')});

let n = jaTem;
for (const id of ids) {
  const p = JSON.parse(fs.readFileSync(path.join(PADROES, `${id}.json`), 'utf-8'));
  n += 1;
  const base = path.join(pasta, `${String(n).padStart(2, '0')}-${id}`);
  const reel = await selectComposition({serveUrl, id: `Reel-${id}`, inputProps: p});
  await renderMedia({composition: reel, serveUrl, codec: 'h264', outputLocation: `${base}.mp4`, inputProps: p});
  const capa = await selectComposition({serveUrl, id: `Capa-${id}`, inputProps: p});
  await renderStill({composition: capa, serveUrl, output: `${base}.png`, inputProps: p});
  fs.writeFileSync(`${base}.txt`, legendaDe(p), 'utf-8');
  console.log(`✓ ${path.basename(base)}`);
}
console.log('Fila pronta.');
