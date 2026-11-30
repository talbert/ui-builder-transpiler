// Self-test helper: evaluate a generated .now.ts with stub Record/Acl/Now and print the rows as JSON.
// Usage: node selftest_fluent_eval.js <file.now.ts>   (only plain JS syntax is used by to_fluent.py output)
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8').split('\n').filter(l => !l.startsWith('import ')).join('\n');
const rows = [];
const Now = { ID: new Proxy({}, { get: (t, k) => k }) };
const Record = (o) => { rows.push({ kind: 'Record', ...o }); return o; };
const Acl = (o) => { rows.push({ kind: 'Acl', ...o }); return o; };
new Function('Now', 'Record', 'Acl', src)(Now, Record, Acl);
process.stdout.write(JSON.stringify(rows));
