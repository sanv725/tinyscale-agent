// The runner exposes only bounded counts and verdicts. Never print rows or counterexamples.
import { spawnSync } from 'node:child_process';
import { appendFileSync, mkdtempSync, realpathSync, rmSync, statSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';
import { isAbsolute, join, relative, sep } from 'node:path';

function input(name) {
  const root = realpathSync(process.env.GITHUB_WORKSPACE || process.cwd());
  const path = realpathSync(join(root, process.env[name] ?? ''));
  const rel = relative(root, path);
  if (!rel || rel.split(sep)[0] === '..' || isAbsolute(rel) || !statSync(path).isFile())
    throw Error('Invalid file');
  return path;
}

export function summary(mode, code, data) {
  if (mode === 'contract' && data.version === 'tinycontract.result.v1'
      && ((code === 0 && data.verdict === 'compatible') || (code === 1 && data.verdict === 'breaking')))
    return {result: data.verdict};
  if (mode === 'csv' && data.version === 'tinydiff.v1') {
    const {status, added, removed, modified, unchanged, rows_before, rows_after} = data;
    if ([added, removed, modified, unchanged, rows_before, rows_after].every(n => Number.isSafeInteger(n) && n >= 0)
        && rows_before === removed + modified + unchanged && rows_after === added + modified + unchanged
        && ((code === 0 && status === 'equal' && !added && !removed && !modified)
          || (code === 1 && status === 'differences_found' && added + removed + modified > 0)))
      return {result:status, added, removed, modified, unchanged};
  }
  throw Error('Incomplete check');
}

function run() {
  const mode = process.argv[2];
  const before = input('BEFORE'), after = input('AFTER');
  const key = process.env.CSV_KEY ?? 'id';
  if (!['contract','csv'].includes(mode) || !key || /^-|[\r\n\0]/.test(key)) throw Error('Invalid input');
  const args = mode === 'csv' ? ['diff','compare',before,after,'--key',key]
    : ['contract','check','--before',before,'--after',after];
  const dir = mkdtempSync(join(tmpdir(),'data-check-'));
  try {
    // Resolve the pinned registry package outside the checkout and its .npmrc/node_modules.
    const proc = spawnSync('npm',['exec','--yes','--ignore-scripts','--registry=https://registry.npmjs.org',
      '--package=tinyscale@0.24.2','--','tinyscale',...args],
      {cwd:dir, encoding:'utf8', timeout:300000, maxBuffer:1048576});
    if (proc.error) throw proc.error;
    const result = summary(mode,proc.status,JSON.parse(proc.stdout));
    console.log(JSON.stringify(result));
    if (process.env.GITHUB_OUTPUT)
      appendFileSync(process.env.GITHUB_OUTPUT, Object.entries(result).map(([k,v])=>k+'='+v+'\n').join(''));
    if (result.result==='breaking') process.exitCode = 1;
  } finally {
    rmSync(dir,{recursive:true,force:true});
  }
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  try { run(); }
  catch { console.error('Check failed. Verify inputs, Node and npm access.'); process.exitCode=2; }
}
