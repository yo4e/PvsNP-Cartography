"""Build and replay the finite controls in a temporary directory."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
TESTS = ('ambient', 'audit', 'discover', 'families', 'flag32', 'pair_rank', 'rank_check', 'split')


def execute(cmd, expected=None):
    result = run(cmd, cwd=HERE, check=True, capture_output=True, timeout=240)
    if result.stderr or (expected is not None and result.stdout != (HERE / expected).read_bytes()):
        raise ArithmeticError(f"replay mismatch for {cmd!r}")


def python_case(job):
    name, options = job
    execute([sys.executable, '-B', *options, name + '.py'], name + '.json')
    return name + (' optimized' if options else ' ordinary')


def main():
    jobs = [(name, opts) for name in TESTS for opts in ([], ['-O'])]
    with TemporaryDirectory() as work, ThreadPoolExecutor(max_workers=4) as pool:
        results = [pool.submit(python_case, job) for job in jobs]
        cpp = str(Path(work) / 'flag28')
        execute(['g++', '-std=c++20', '-Wall', '-Wextra', '-Werror', '-pedantic',
                 '-O3', 'flag28.cpp', '-o', cpp])
        execute([cpp], 'flag28.txt')
        print('flag28 C++20 matched')
        for r in results:
            print(r.result(), 'matched')


if __name__ == '__main__':
    main()
