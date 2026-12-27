"""Recompute the finite records offline and test two corrupted certificates."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SUITE = [('cuts.py', 'cuts.json'), ('flag_checks.py', 'flag_checks.json'),
         ('flat_checks.py', 'flat_checks.json'), ('lines.py', 'lines.txt'),
         ('orbit_check.py', 'orbit_check.json')]


def compare(cmd, expected):
    p = subprocess.run(cmd, cwd=HERE, capture_output=True)
    if p.returncode or p.stderr or p.stdout != expected:
        raise RuntimeError((cmd, p.returncode, p.stderr[:400], p.stdout[:200]))


def run(job):
    script, out, flags = job
    compare([sys.executable, '-B', *flags, script], (HERE / out).read_bytes())
    return ' '.join(['ok', *flags, script, out])


def orbit(directory):
    exe = str(directory / 'orbit')
    compare(['g++', '-std=c++20', '-O3', '-Wall', '-Wextra', '-Werror',
             'orbit.cpp', '-o', exe], b'')
    compare([exe], (HERE / 'orbit.txt').read_bytes())
    print('ok C++20 orbit.cpp orbit.txt')


def reject(directory, name, old, new, checker, why):
    s = (HERE / name).read_text(encoding='utf-8')
    if old not in s:
        raise ValueError(old)
    (directory / name).write_text(s.replace(old, new, 1), encoding='utf-8')
    cmd = directory / checker if name == checker else HERE / checker
    p = subprocess.run([sys.executable, '-B', '-O', str(cmd)], cwd=directory,
                       capture_output=True)
    if p.returncode == 0 or ('ArithmeticError: ' + why).encode() not in p.stderr:
        raise ArithmeticError((name, why))
    print('rejected', name, old, '->', new)


if __name__ == '__main__':
    jobs = [(s, out, flags) for s, out in SUITE for flags in ([], ['-O'])]
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        with ThreadPoolExecutor(max_workers=3) as pool:
            census = pool.submit(orbit, temp)
            results = list(pool.map(run, jobs))
            census.result()
        for line in results:
            print(line)
        reject(temp, 'orbit.txt', 'term 0 1', 'term 0 2', 'orbit_check.py',
               'failed orbit certificate')
        reject(temp, 'lines.py', '(0, 1, 0)', '(0, 1, 73)', 'lines.py',
               'failed support certificate')
