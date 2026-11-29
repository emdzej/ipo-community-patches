const Y = require(process.argv[2]); const fs = require('fs');
const [, , , inp, out, mode] = process.argv;
if (mode === 'tojson') fs.writeFileSync(out, JSON.stringify(Y.parse(fs.readFileSync(inp, 'utf8'))));
else fs.writeFileSync(out, Y.stringify(JSON.parse(fs.readFileSync(inp, 'utf8')), { lineWidth: 0, blockQuote: 'literal', indent: 2 }));
