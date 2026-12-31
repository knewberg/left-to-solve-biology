"""Verify release records, previous archive digests and the aggregate tables."""
from pathlib import Path
from hashlib import sha256
import re
from zipfile import ZipFile
import residual

def archive_checks():
    roots = list(Path("prior").glob("*.zip"))
    assert len(roots)==3
    for f in sorted(roots):
        with ZipFile(f) as z:
            names=set(z.namelist())
            assert len(names)==len(z.namelist())
            [s]=[p for p in names if p.endswith("SHA256SUMS")]
            seen={s}
            for row in z.read(s).decode().splitlines():
                digest,rel=row.split("  ",1)
                key=str(Path(s).parent / rel)
                assert key not in seen and sha256(z.read(key)).hexdigest()==digest, key
                seen.add(key)
            assert seen==names,seen^names
            print("Prior package",f,len(names),"files checked")

def read_run(cap):
    source = sha256(Path('proof.py').read_bytes()).hexdigest()
    base=Path(f"proof{cap}")
    assert base.with_suffix(".sha").read_text().split()==[source,"proof.py"]
    log=base.with_suffix(".log").read_text()
    assert re.search(r'Exit status: 0\s*$',log)
    clock=re.search(r'Elapsed .*?: (\d+:\d+\.\d\d)',log)[1]
    m,s=clock.split(":")
    wall=6000*int(m)+int(s.replace(".",""))
    assert 0<wall<60000
    output=base.with_suffix(".out").read_text()
    assert f"p(K)={cap}" in output.splitlines()[-1]
    peak=max(map(int,re.findall(r"KiB (\d+)",output)))
    assert 0<peak<2097152
    assert "timeout --kill-after=5 600 taskset" in log and "--unshare-all" in log
    assert "run.py 22" in log if cap==22 else "run.py 22" not in log
    return clock,wall,peak,source

def tables():
    counts,obs=residual.check()
    times=["Half-perimeter\tWall time\tPeak Python RSS KiB\tSource SHA-256"]
    rows=[]
    total=0
    for cap in (21,22):
        stamp,wall,peak,source=read_run(cap)
        total+=wall
        times.append(f"{cap}\t{stamp}\t{peak}\t{source}")
        masks,initial,desc,marked=counts[cap]
        n={21:150634605,22:1013274142}[cap]
        title={21:"21, one Q–Q edge",22:"22, all Q of degree two"}[cap]
        rows.append(f"| [{title}](proof{cap}.out) | {n:,} | {masks:,} | {initial:,} | {marked:,} | {stamp} |")
    print("Contacts checked by controls, retained placements",sum(q[0] for q in counts.values()))
    print("Sum of elapsed times",total//6000,"minutes",total%6000/100,"seconds")
    return "\n".join(times)+"\n",obs,rows,total,source

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    archive_checks()
    times,obs,_,_,_=tables()
    assert Path("timings.tsv").read_text()==times
    assert Path("obstructions.tsv").read_text()==obs
    print("PASS prior packages, timings and transcript checks")
