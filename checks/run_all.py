"""Run every script and report PASS/FAIL.   Usage:  python scripts/run_all.py"""
import subprocess, sys, pathlib

here = pathlib.Path(__file__).parent
scripts = sorted(p for p in here.glob("*.py") if p.name not in ("dmlib.py", "run_all.py", "build_site.py"))
failed = 0
for s in scripts:
    res = subprocess.run([sys.executable, str(s)], cwd=here, capture_output=True, text=True)
    ok = res.returncode == 0
    failed += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {s.name}")
    if not ok:
        print(res.stdout[-1500:], res.stderr[-1500:])
print(f"\n{len(scripts) - failed}/{len(scripts)} scripts passed.")
sys.exit(1 if failed else 0)
