"""Replay saved output and require specific mutants to be detected."""
from hashlib import sha256
from pathlib import Path
from subprocess import run, PIPE
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent


def execute(path, opt):
    return run([sys.executable, '-B', *opt, str(path)], cwd=ROOT,
               stdin=PIPE, stdout=PIPE, stderr=PIPE, check=False)


for task in ('upper', 'geometry', 'checks'):
    data = (ROOT / (task+'.txt')).read_bytes()
    for mode in ([], ['-O']):
        out = execute(ROOT / (task+'.py'), mode)
        if out.returncode or out.stderr or out.stdout != data:
            raise RuntimeError((task, mode, out.returncode, out.stderr[:400]))
    print('matched ordinary and optimized', task, sha256(data).hexdigest())

with TemporaryDirectory() as d:
    mutant = Path(d)/'mutant.py'
    for task, old, new, reason in [
        ('upper', '65 << j', '33 << j', 'moment and polynomial disagreement'),
        ('upper', 'NU*e-1', 'NU*e', 'weighted cost'),
        ('geometry', 'if i & ell and not i & m', 'if not i & m', 'wedge and restriction'),
        ('geometry', 'len(survivors) == 368', 'len(survivors) == 32', 'weak quarter masks'),
        ('checks', '(20, -1280)', '(20, -2048)', 'signed sum'),
        ('checks', 'range(256,265,2)', 'range(256,267,2)', 'projection gap')]:
        src = (ROOT / (task+'.py')).read_text()
        if src.count(old) != 1:
            raise RuntimeError(('bad target',old))
        mutant.write_text(src.replace(old,new))
        out = execute(mutant, ['-O'])
        if not out.returncode or not out.stderr.decode().strip().endswith(': '+reason):
            raise RuntimeError((old, out.returncode, out.stderr[:400]))
        print('rejected',task,old,'->',new)
