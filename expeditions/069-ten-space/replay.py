"""Run offline controls and challenge four specific guards."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, PIPE
from hashlib import sha256
import sys

root=Path(__file__).resolve().parent

def execute(file,opt):
    return run([sys.executable,'-B',*opt,str(file)],cwd=root,
               stdout=PIPE,stderr=PIPE,check=False)

for task in ('checks','geometry','upper','shifts'):
    output=(root/(task+'.txt')).read_bytes()
    for opt in ([],['-O']):
        p=execute(root/(task+'.py'),opt)
        if p.returncode or p.stderr or p.stdout!=output:
            raise RuntimeError((task,p.returncode,p.stderr[:300]))
    print(task,sha256(output).hexdigest())

with TemporaryDirectory() as d:
    for task,old,new,why in [
        ('checks','9:222','9:220','numerical guard'),
        ('geometry','nullity==holes+affine_dim','nullity==affine_dim','geometry check failed'),
        ('upper','33<<i','17<<i','upper control failed'),
        ('shifts','(0,1,6,11)','(0,1,6,12)','shift guard')]:
        src=(root/(task+'.py')).read_text()
        if src.count(old)!=1:
            raise ValueError(old)
        tmp=Path(d)/'mutant.py'
        tmp.write_text(src.replace(old,new))
        proc=execute(tmp,['-O'])
        if not proc.returncode or why not in proc.stderr.decode().splitlines()[-1]:
            raise RuntimeError((old,proc.stderr))
        print('rejected',task,old,'->',new)
