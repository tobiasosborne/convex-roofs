// Strictly render the working node using the current source and built TeX-node index.
// From the repository root: bin/light -- node src/mc-largen/render.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { dagIds, dictIds, renderDoc } from '../../print/render/render.mjs';

const root = fileURLToPath(new URL('../../', import.meta.url));
const node = path.join(root, 'nodes/mc-largen.md');
const built = path.join(root, 'print/build/md');
const sources = [path.join(root, 'nodes'), path.join(built, 'nodes')];
const present = [...new Set(sources.flatMap(dir => fs.readdirSync(dir)
    .filter(file => file.endsWith('.md')).map(file => file.slice(0, -3))))];
const scratch = path.join(root, 'scratch/mc-largen');
fs.mkdirSync(scratch, { recursive: true });
const indexPath = path.join(scratch, `render-index-${process.pid}.json`);
try {
    const index = { present, dag: dagIds(), dict: dictIds(path.join(built, 'dictionary.md')) };
    fs.writeFileSync(indexPath, JSON.stringify(index));
    const { warnings, unresolved, mathErrors, counts } = renderDoc(node, { indexPath, tolerant: false });
    console.log(JSON.stringify({ warnings, unresolved, mathErrors, counts }, null, 2));
    if (warnings.length || unresolved.length || mathErrors.length) process.exitCode = 1;
} finally {
    fs.rmSync(indexPath, { force: true });
}
