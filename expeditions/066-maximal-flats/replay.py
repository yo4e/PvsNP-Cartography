"""Offline replay and negative checks for Expedition 066."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import json

HERE = Path(__file__).resolve().parent
NAMES = ('deep_checks', 'edge_checks', 'next', 'eleven')


def replay(job):
    name, flags = job
    cmd = [sys.executable, '-B', *flags, name+'.py']
    out = subprocess.run(cmd, cwd=HERE, capture_output=True)
    expected = (HERE/(name+'.json')).read_bytes()
    if out.returncode or out.stderr or out.stdout != expected:
        raise RuntimeError((name, flags, out.returncode, out.stderr[:500]))
    return ' '.join(['ok', *flags, name+'.py', name+'.json'])


def reject(name, old, new, reason):
    code = (HERE/(name+'.py')).read_text(encoding='utf-8')
    if code.count(old) != 1:
        raise ValueError(old)
    with TemporaryDirectory() as td:
        tmp = Path(td)/'trial.py'
        tmp.write_text(code.replace(old, new), encoding='utf-8')
        out = subprocess.run([sys.executable, '-B', '-O', str(tmp)],
                             cwd=td, capture_output=True)
        if out.returncode == 0 or reason.encode() not in out.stderr:
            raise RuntimeError((name, old, new, out.stderr[:400]))
    print('rejected', name, old, '->', new)


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(replay, [(n, f) for n in NAMES for f in ([], ['-O'])]):
            print(line)
    data = json.loads((HERE/'next.json').read_text(encoding='utf-8'))
    if [(x['a'],x['s']) for x in data] != [(a,s) for a in (3,4) for s in range(1,6)]:
        raise ValueError('missing cases')
    reject('deep_checks', 'first[j][z] = total', 'first[j][z] = 0',
           'RuntimeError: deep cut check failed')
    reject('edge_checks', 'e%4 == 2', 'e%4 == 1', 'ArithmeticError: failed boundary control')
    reject('next', 'if bit(x) == 0', 'if bit(x) == 1',
           'ArithmeticError: next-boundary check failed')
    reject('eleven', 'not x & 1', 'not x & 2',
           'ArithmeticError: eleven-bit check failed')
