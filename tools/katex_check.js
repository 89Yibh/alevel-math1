// อ่าน JSON [[id, latex, display], ...] จาก stdin แล้วลอง render ด้วย KaTeX
const katex = require('katex');
require('katex/contrib/mhchem');
let buf = '';
process.stdin.on('data', d => buf += d);
process.stdin.on('end', () => {
  const items = JSON.parse(buf);
  let bad = 0;
  for (const [id, tex, display] of items) {
    try {
      katex.renderToString(tex, { displayMode: display, throwOnError: true, strict: false, trust: false });
    } catch (e) {
      bad++;
      console.log(`KATEX ${id}: ${String(e.message).slice(0, 200)}  <<${tex.slice(0, 120)}>>`);
    }
  }
  process.exit(bad ? 1 : 0);
});
