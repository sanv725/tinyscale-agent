"""Synthetic id,value exports only. Run with Python 3.12, csv-diff 1.2 and DuckDB 1.4.4."""
import csv
import json
import random
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def compare(method):
    if method == 'python':
        def load(path):
            with open(path, newline='') as f:
                return {r['id']: r['value'] for r in csv.DictReader(f)}
        a, b = load('before.csv'), load('after.csv')
        common = a.keys() & b.keys()
        changed = sum(a[k] != b[k] for k in common)
        return [len(b)-len(common), len(a)-len(common), changed, len(common)-changed]
    if method == 'duckdb':
        import duckdb
        return list(duckdb.sql("""
            SELECT count(*) FILTER (WHERE a.id IS NULL),
                   count(*) FILTER (WHERE b.id IS NULL),
                   count(*) FILTER (WHERE a.value <> b.value),
                   count(*) FILTER (WHERE a.value = b.value)
            FROM read_csv('before.csv', header=true, all_varchar=true) a
            FULL JOIN read_csv('after.csv', header=true, all_varchar=true) b USING (id)
        """).fetchone())
    if method == 'csv-diff':
        result = subprocess.check_output([str(Path(sys.executable).with_name('csv-diff')), 'before.csv',
                                          'after.csv', '--key=id', '--json'])
        data = json.loads(result)
        added, removed, modified = [len(data[k]) for k in ('added','removed','changed')]
        with open('before.csv', newline='') as f:
            unchanged = sum(1 for _ in csv.DictReader(f)) - removed - modified
        return [added, removed, modified, unchanged]
    raise ValueError(method)


def benchmark(cli):
    with tempfile.TemporaryDirectory() as tmp:
        for side, ids in [('before',range(100000)),('after',range(1000,101000))]:
            keys = list(ids)
            random.Random(side).shuffle(keys)
            with (Path(tmp)/(side+'.csv')).open('w',newline='') as out:
                writer = csv.writer(out)
                writer.writerow(['id','value'])
                for k in keys:
                    writer.writerow([f'{k:07}', 'new' if side=='after' and k%100==0 else 'old'])
        times = {name:[] for name in ('tinydiff','csv-diff','duckdb','python')}
        for i in range(6):
            methods = list(times)
            random.Random(i).shuffle(methods)
            for method in methods:
                native = method == 'tinydiff'
                cmd = (['node',str(cli),'diff','compare','before.csv','after.csv','--key','id']
                       if native else [sys.executable,str(Path(__file__).resolve()),'--worker',method])
                start = time.perf_counter()
                result = subprocess.run(cmd,cwd=tmp,capture_output=True,timeout=60)
                ms = (time.perf_counter()-start)*1000
                if result.returncode != int(native):
                    raise RuntimeError(result.stderr.decode()[:600])
                data = json.loads(result.stdout)
                if native:
                    assert data['status']=='differences_found'
                    data = [data[k] for k in ('added','removed','modified','unchanged')]
                if data != [1000,1000,990,98010]:
                    raise ValueError((method,data))
                if i:
                    times[method].append(round(ms,1))
        for method, values in times.items():
            print(method,statistics.median(values),'ms',values)


if __name__ == '__main__':
    if sys.argv[1]=='--worker':
        print(json.dumps(compare(sys.argv[2])))
    else:
        benchmark(Path(sys.argv[1]).resolve(strict=True))
