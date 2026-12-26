"""Replay the saved evaluations and check a few malformed inputs, offline."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SUITE = [('find.py', 'points.json'), ('cover.py', 'cover.json'),
         ('special.py', 'special.json'), ('residue.py', 'residue.txt'),
         ('check.py points.json', 'four.json'), ('check.py cover.json', 'five.json'),
         ('space.py', 'space.json'), ('blocks.py', 'blocks.json')]


def run(one):
    cmd, saved, flags = one
    result = subprocess.run([sys.executable, '-B', *flags, *cmd.split()],
                            cwd=HERE, capture_output=True)
    if result.returncode or result.stderr or result.stdout != (HERE / saved).read_bytes():
        raise RuntimeError((cmd, flags, result.returncode, result.stderr[:500], saved))
    return ' '.join(['ok', *flags, cmd, saved])


def read(file):
    return json.loads((HERE / file).read_text(encoding='utf-8'))


def controls():
    for file, end, size in [('four.json', 24, 32), ('five.json', 33, 31)]:
        rows = read(file)
        if ([r['b'] for r in rows] != list(range(7, end+1))
                or any(r['union_size'] != size or r['inverse_degree'] != 2*r['b']-7
                       for r in rows)):
            raise ArithmeticError(file)
    cases = [('points.json', 'y', 52, 'bad elementary coefficients'),
             ('cover.json', 'roots', [11, 103, 109], 'wrong L roots'),
             ('points.json', 'modulus', 129, 'reducible modulus'),
             ('cover.json', 'modulus', 129, 'reducible modulus')]
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp) / 'broken.json'
        for file, key, value, message in cases:
            data = read(file)
            rows = data['finite'] if isinstance(data, dict) else data
            rows[0][key] = value
            out.write_text(json.dumps(data), encoding='utf-8')
            trial = subprocess.run([sys.executable, '-B', '-O', 'check.py', str(out)],
                                   cwd=HERE, capture_output=True)
            if trial.returncode == 0 or ('ValueError: ' + message).encode() not in trial.stderr:
                raise ArithmeticError((file, key, message))
            print('rejected', file, key, message)


if __name__ == '__main__':
    jobs = [(cmd, saved, flag) for cmd, saved in SUITE for flag in ([], ['-O'])]
    with ThreadPoolExecutor(max_workers=3) as pool:
        for line in pool.map(run, jobs):
            print(line)
    controls()
