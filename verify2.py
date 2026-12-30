#!/usr/bin/env python3
"""Second, independent encoding (Sinz at-most-(n-k) sequential counter on negated variables) for the centre UNSAT claims.
Usage: KISSAT=/path/to/kissat python3 verify2.py [m ...]
Shares no cardinality code with verify.py."""
import json, os, subprocess, sys, tempfile

class Enc:
    def __init__(self, n): self.nv = n; self.cl = []
    def new(self): self.nv += 1; return self.nv
def cnf2(A, k):
    A = sorted(A); n = len(A); idx = {a: i + 1 for i, a in enumerate(A)}
    S = set(A); e = Enc(n)
    for a in A:
        for b in A:
            if b > a and (a + b) % 2 == 0 and (a + b) // 2 in S:
                e.cl.append([-idx[a], -idx[(a + b) // 2], -idx[b]])
    m = n - k  # at most m variables false; y_i = not x_i, literal -i
    if m < 0:
        e.cl.append([1]); e.cl.append([-1]); return e.nv, e.cl
    if m == 0:
        e.cl += [[i + 1] for i in range(n)]; return e.nv, e.cl
    aux = {}
    for i in range(1, n):
        for j in range(1, m + 1): aux[(i, j)] = e.new()
    y = lambda i: -i
    e.cl.append([-y(1), aux[(1, 1)]])
    for j in range(2, m + 1): e.cl.append([-aux[(1, j)]])
    for i in range(2, n):
        e.cl.append([-y(i), aux[(i, 1)]])
        e.cl.append([-aux[(i - 1, 1)], aux[(i, 1)]])
        for j in range(2, m + 1):
            e.cl.append([-y(i), -aux[(i - 1, j - 1)], aux[(i, j)]])
            e.cl.append([-aux[(i - 1, j)], aux[(i, j)]])
        e.cl.append([-y(i), -aux[(i - 1, m)]])
    e.cl.append([-y(n), -aux[(n - 1, m)]])
    return e.nv, e.cl

def main():
    # self-test encoding on brute-force small cases via kissat is in run_tests;
    # here: rerun centres
    data = json.load(open(os.path.join(os.path.dirname(__file__), "data/results.json")))
    kissat = os.environ.get("KISSAT", "kissat")
    only = [int(x) for x in sys.argv[1:]]
    for ms, d in data["centres_by_m"].items():
        m, k = d["m"], d["k"]
        if only and m not in only: continue
        for c in d["centres"]:
            host = sorted([2 * i for i in range(m)] + [c])
            nv, cl = cnf2(host, k)
            with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as f:
                f.write(f"p cnf {nv} {len(cl)}\n")
                for cc in cl: f.write(" ".join(map(str, cc)) + " 0\n")
                path = f.name
            p = subprocess.run([kissat, "-q", path], capture_output=True, text=True)
            os.unlink(path)
            assert p.returncode == 20, (m, c, p.returncode)
            print(f"sinz centre m={m} c={c} UNSAT OK", flush=True)
    print("PASS2")

if __name__ == "__main__":
    main()
