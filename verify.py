#!/usr/bin/env python3
"""Literal witness verification + CNF regeneration for Erdős #201 centres.
Usage: KISSAT=/path/to/kissat python3 verify.py [--centres]
Without --centres: checks every stored witness literally (fast).
With --centres: also reruns Kissat on each centre CNF (sequential-counter
encoding) and requires UNSAT. Kissat is not bundled; set $KISSAT or have
'kissat' on PATH."""
import json, os, subprocess, sys, tempfile

def ap_free(S):
    S = sorted(S); s = set(S)
    return all(not (a < b < c and a + c == 2 * b)
               for a in S for b in S for c in S)

def check_witness(host, sel, k, label):
    assert len(sel) == k and len(set(sel)) == k, (label, len(sel), k)
    assert set(sel) <= set(host), label
    assert ap_free(sel), label

def cnf(A, k):
    """AP-triple clauses + sequential-counter at-least-k (equivalence form)."""
    A = sorted(A); n = len(A); idx = {a: i + 1 for i, a in enumerate(A)}
    S = set(A); cl = []; nv = n
    for a in A:
        for b in A:
            if b > a and (a + b) % 2 == 0 and (a + b) // 2 in S:
                cl.append([-idx[a], -idx[(a + b) // 2], -idx[b]])
    s = {}
    def get(i, j):
        if j <= 0: return True
        if i <= 0 or j > i: return False
        return s[(i, j)]
    def add(c):
        out = []
        for x in c:
            if x is True: return
            if x is False: continue
            out.append(x)
        cl.append(out)
    def neg(x):
        return False if x is True else True if x is False else -x
    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            if i == n and j < k: continue
            nv += 1; s[(i, j)] = nv
    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            if i == n and j < k: continue
            sij, prev, prev1, li = s[(i, j)], get(i - 1, j), get(i - 1, j - 1), i
            add([neg(prev), sij]); add([-li, neg(prev1), sij])
            add([-sij, prev, li]); add([-sij, prev, prev1])
    cl.append([s[(n, k)]])
    return nv, cl

def main():
    data = json.load(open(os.path.join(os.path.dirname(__file__), "data/results.json")))
    total = 0
    for ms, d in data["centres_by_m"].items():
        m, k = d["m"], d["k"]
        odds = list(range(1, 2 * m - 1, 2))
        assert sorted(d["centres"] + [int(c) for c in d["witnesses"]]) == odds, m
        for cs, sel in d["witnesses"].items():
            host = sorted([2 * i for i in range(m)] + [int(cs)])
            check_witness(host, sel, k, f"m{m} c{cs}"); total += 1
        print(f"m={m} k={k} centres={d['centres']} witnesses={len(d['witnesses'])} OK")
    for key, sel in data["pairs50_witnesses"].items():
        a, b = map(int, key.split(","))
        host = sorted([2 * i for i in range(50)] + [a, b])
        check_witness(host, sel, 17, f"pair {key}"); total += 1
    assert len(data["pairs50_witnesses"]) == 1176
    print(f"pairs50 witnesses=1176 OK; total witnesses={total}")
    # negative controls
    assert not ap_free([0, 1, 2])
    assert ap_free([0, 1, 3, 4])
    some = next(iter(data["pairs50_witnesses"].values()))
    bad = list(some); bad[0] = bad[1]
    try:
        check_witness(list(range(200)), bad, 17, "control"); raise SystemExit("control failed")
    except AssertionError:
        pass
    print("negative controls OK")
    if "--centres" in sys.argv:
        kissat = os.environ.get("KISSAT", "kissat")
        for ms, d in data["centres_by_m"].items():
            m, k = d["m"], d["k"]
            for c in d["centres"]:
                host = sorted([2 * i for i in range(m)] + [c])
                nv, cl = cnf(host, k)
                with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as f:
                    f.write(f"p cnf {nv} {len(cl)}\n")
                    for cc in cl: f.write(" ".join(map(str, cc)) + " 0\n")
                    path = f.name
                p = subprocess.run([kissat, "-q", path], capture_output=True, text=True)
                os.unlink(path)
                assert p.returncode == 20, (m, c, p.returncode)
                print(f"centre m={m} c={c} UNSAT OK", flush=True)
    print("PASS")

if __name__ == "__main__":
    main()
