# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""V2 audit: fresh seeds, stronger K, corrected C15 (see PREREG_V2.md)."""
import json

from audit import run_set

SETS = {"A": 2732000, "B": 2742000}


def main():
    results = {}
    for name, base in SETS.items():
        res = run_set(base, k_sync=6.0, k_spacing=4.0, c15_radii=(0.25, 2.0, 4.0))
        passed = sum(1 for ok, _ in res.values() if ok)
        results[name] = {"passed": passed, "total": len(res),
                         "claims": {k: {"pass": ok, "metrics": m}
                                    for k, (ok, m) in res.items()}}
        print(f"V2 Set {name} (seed base {base}): {passed}/{len(res)}")
        for k in sorted(res, key=lambda s: int(s[1:])):
            ok, m = res[k]
            print(f"  {k}: {'PASS' if ok else 'FAIL'}  {m}")
    with open("results_v2.json", "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    main()
