// resolve.cjs <inpax cli entry>: prints the yaml and parser module paths the CLI itself uses.
const { createRequire } = require('module');
const path = require('path');
const r = createRequire(path.join(path.dirname(path.dirname(process.argv[2])), 'package.json'));
console.log(r.resolve('yaml'), r.resolve('@emdzej/inpax-parser'));
