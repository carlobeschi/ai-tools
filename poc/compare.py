"""POC: compare HN devs with GitHub usage traces (file markers) per category.

Usage: python3 poc/compare.py poc/out/hn_bootstrap_<date>.json poc/out/usage_traces_<date>.json
Prints a Markdown table and Spearman's rank correlation per category.
"""
import json, sys


def ranks(vals):
    order = sorted(range(len(vals)), key=lambda i: -vals[i])
    r = [0.0] * len(vals)
    i = 0
    while i < len(order):  # average ranks for ties
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(x, y):
    rx, ry = ranks(x), ranks(y)
    n = len(x)
    mx, my = sum(rx) / n, sum(ry) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    vx = sum((a - mx) ** 2 for a in rx) ** .5
    vy = sum((b - my) ** 2 for b in ry) ** .5
    return cov / (vx * vy)


hn = json.load(open(sys.argv[1]))
tr = json.load(open(sys.argv[2]))
for cat, rows in hn["categories"].items():
    print(f"\n### {cat}\n")
    print("| Tool | HN devs (90% CI) | Rank CI | File trace | Files |")
    print("|---|---|---|---|---|")
    xs, ys, names = [], [], []
    for key, t in tr["tools"].items():
        if t["category"] != cat:
            continue
        h = rows.get(t["name"])
        f = next((x for x in t["traces"] if x["kind"] == "file"), None)
        hv = f"{h['hn_devs']} ({h['ci90'][0]}-{h['ci90'][1]})" if h else "n/a"
        rk = f"{h['rank_ci90'][0]}-{h['rank_ci90'][1]}" if h else ""
        print(f"| {t['name']} | {hv} | {rk} | {f['q'] if f else 'none'} | {f['total'] if f else ''} |")
        if h and f and f["total"] is not None and "(files, not repos)" not in f["note"] and "candidate" not in f["note"]:
            xs.append(h["hn_devs"]); ys.append(f["total"]); names.append(t["name"])
    if len(xs) >= 3:
        print(f"\nSpearman rho (HN devs vs files, n={len(xs)}: {', '.join(names)}): {spearman(xs, ys):.2f}")
