"""Offline exact replay. Start from this directory or use an absolute path."""
from pathlib import Path
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
import hashlib
import sys

ROOT = Path(__file__).resolve().parent
def execute(args):
    x = run(args,cwd=ROOT,stdout=PIPE,stderr=PIPE,check=True)
    if x.stderr:
        raise RuntimeError(x.stderr)
    return x.stdout

def verify(args, name):
    data = execute(args)
    if data != (ROOT/name).read_bytes():
        raise ValueError(name)
    return hashlib.sha256(data).hexdigest()

with TemporaryDirectory() as d:
    path = Path(d)/"spaces"
    execute(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror','spaces.cpp','-o',str(path)])
    print('spaces.txt',verify([str(path)],'spaces.txt'),flush=True)
for name in ('independent','checks','weight_eight'):
    s = verify([sys.executable,'-B',name+'.py'],name+'.txt')
    if verify([sys.executable,'-O','-B',name+'.py'],name+'.txt') != s:
        raise ValueError(name)
    print(name+'.txt',s,flush=True)
