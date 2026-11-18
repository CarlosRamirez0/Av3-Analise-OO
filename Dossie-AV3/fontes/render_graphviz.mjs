import { readFile, writeFile } from 'node:fs/promises';
import { pathToFileURL } from 'node:url';

const nodeModules = 'C:/Users/MICRO/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const { instance } = await import(pathToFileURL(`${nodeModules}/@viz-js/viz/dist/viz.js`));
const sharpModule = await import(pathToFileURL(`${nodeModules}/sharp/dist/index.mjs`));
const sharp = sharpModule.default;

const [inputPath, outputPath, engine = 'neato'] = process.argv.slice(2);
if (!inputPath || !outputPath) {
  throw new Error('Uso: node render_graphviz.mjs entrada.dot saida.png');
}

const viz = await instance();
const dot = await readFile(inputPath, 'utf8');
const svg = viz.renderString(dot, { format: 'svg', engine });
await sharp(Buffer.from(svg), { density: 240 }).png().toFile(outputPath);
