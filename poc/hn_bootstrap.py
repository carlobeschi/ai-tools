"""POC (option A, light): uncertainty and a quoting check for HN devs, for selected categories.

Recounts HN devs from the curated setup threads (Algolia items API, one request per thread), then:
- bootstrap over developers (authors resampled with replacement, 2,000 rounds) -> 90% interval for
  each tool's count and for its rank in the category;
- sensitivity: the same count after removing text that quotes the thread's own question
  (a thread that lists tools in its questions gets them repeated in answers).

Usage: python3 poc/hn_bootstrap.py --threads-dir DIR [--categories terminal,editors]
Threads missing from DIR are downloaded there. Writes poc/out/hn_bootstrap_<date>.json.
"""
import argparse, datetime, html, json, os, random, re, urllib.request

CFG = "scripts/tracked_tools.json"


def text(n):
    return html.unescape(re.sub(r"<[^>]+>", " ", n.get("text") or ""))


def load_thread(d, sid):
    p = os.path.join(d, f"thread{sid}.json")
    if not os.path.exists(p):
        with urllib.request.urlopen(f"https://hn.algolia.com/api/v1/items/{sid}") as r, open(p, "wb") as f:
            f.write(r.read())
    return json.load(open(p))


def question_stripper(post):
    lines = [re.sub(r"\s+", " ", l).strip(" -") for l in re.split(r"\n|<p>|\?", html.unescape(post.get("text") or ""))]
    lines = [re.sub(r"<[^>]+>", " ", l).strip() for l in lines]
    lines = [l for l in lines if len(l.split()) >= 4]

    def strip(t):
        n = re.sub(r"\s+", " ", t)
        for l in lines:
            n = n.replace(l, " ")
        return n
    return strip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads-dir", required=True)
    ap.add_argument("--categories", default="terminal,editors")
    ap.add_argument("--rounds", type=int, default=2000)
    a = ap.parse_args()
    cfg = json.load(open(CFG))
    since = int(datetime.datetime.fromisoformat(cfg["hn_devs_since"]).replace(tzinfo=datetime.timezone.utc).timestamp())
    comments = []  # (author, text, text_without_quoted_question)
    for sid in cfg["setup_threads"]:
        post = load_thread(a.threads_dir, sid)
        strip = question_stripper(post)

        def walk(n):
            for c in n.get("children") or []:
                if c.get("author") and c.get("text") and (c.get("created_at_i") or 0) >= since:
                    t = text(c)
                    comments.append((c["author"], t, strip(t)))
                walk(c)
        walk(post)
    authors = sorted({c[0] for c in comments})
    out = {"date": datetime.date.today().isoformat(), "comments": len(comments), "authors": len(authors),
           "rounds": a.rounds, "categories": {}}
    rng = random.Random(42)
    for cat in a.categories.split(","):
        tools = cfg["categories"][cat]
        hits, hits_clean = {}, {}
        for name, t in tools.items():
            rx = re.compile(t["re"], 0 if t.get("cs") else re.I)
            hits[name] = {c[0] for c in comments if rx.search(c[1])}
            hits_clean[name] = {c[0] for c in comments if rx.search(c[2])}
        idx = {au: i for i, au in enumerate(authors)}
        member = {n: [idx[x] for x in s] for n, s in hits.items()}
        draws = {n: [] for n in tools}
        ranks = {n: [] for n in tools}
        for _ in range(a.rounds):
            w = [0] * len(authors)
            for _ in range(len(authors)):
                w[rng.randrange(len(authors))] += 1
            counts = {n: sum(w[i] for i in member[n]) for n in tools}
            order = sorted(tools, key=lambda n: -counts[n])
            for r, n in enumerate(order, 1):
                ranks[n].append(r)
            for n in tools:
                draws[n].append(counts[n])

        def q(v, p):
            v = sorted(v)
            return v[int(p * (len(v) - 1))]
        out["categories"][cat] = {
            n: {"hn_devs": len(hits[n]), "ci90": [q(draws[n], .05), q(draws[n], .95)],
                "rank_ci90": [q(ranks[n], .05), q(ranks[n], .95)],
                "hn_devs_without_quoted_question": len(hits_clean[n])}
            for n in sorted(tools, key=lambda n: -len(hits[n]))}
    os.makedirs("poc/out", exist_ok=True)
    p = f"poc/out/hn_bootstrap_{out['date']}.json"
    json.dump(out, open(p, "w"), indent=1)
    print("wrote", p)
    for cat, rows in out["categories"].items():
        print(f"\n{cat}")
        for n, r in list(rows.items())[:12]:
            print(f"  {n:34} {r['hn_devs']:4}  90% {r['ci90']}  rank {r['rank_ci90']}  no-quote {r['hn_devs_without_quoted_question']}")


if __name__ == "__main__":
    main()
