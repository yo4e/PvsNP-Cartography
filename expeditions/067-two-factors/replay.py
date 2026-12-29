"""Re-run the local controls, including failures on deliberately broken copies."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here=Path(__file__).resolve().parent


def run(args):
    return subprocess.run(args, cwd=here, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


def verify(task,expected,tag):
    p=run(task)
    if p.returncode or p.stderr or p.stdout!=expected:
        raise RuntimeError((tag,p.returncode,p.stderr[:500],p.stdout[:100]))
    print("matched",tag)


def main():
    for name,ext in (("checks","json"),("counts","txt"),("triangles","txt"),
                     ("sections","json")):
        expected=(here/(name+"."+ext)).read_bytes()
        for opts in ([],["-O"]):
            verify([sys.executable,"-B",*opts,name+".py"],expected,
                   name+(" optimized" if opts else " ordinary"))
    with TemporaryDirectory() as tmp:
        app=os.path.join(tmp,"direct")
        verify(["g++","-std=c++17","-Wall","-Wextra","-Werror","-O2",
                "direct.cpp","-o",app],b"","compile")
        verify([app],(here/"direct.txt").read_bytes(),"direct")
        for old,new,reason in [
            ("if i<=1)","if i<=0)","kernel on trace hyperplane"),
            ("1 not in sizes","2 not in sizes","mixed quarters"),
            ("2,1025,4,8","2,1024,4,8","local counterexample"),
            ("price(2047-exp)>12","price(2047-exp)>13","cut moment")]:
            src=(here/"checks.py").read_text()
            if src.count(old)!=1:
                raise RuntimeError(old)
            path=Path(tmp,"mutant.py")
            path.write_text(src.replace(old,new))
            p=run([sys.executable,"-B","-O",str(path)])
            if p.returncode==0 or not p.stderr.decode().rstrip().endswith("ArithmeticError: "+reason):
                raise RuntimeError((old,p.stderr[-300:]))
            print("rejected",reason)


if __name__=="__main__":
    main()
