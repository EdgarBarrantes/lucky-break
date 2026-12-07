"""Search the fact bank (me/facts.md): tiny BM25 retrieval, no dependencies.

Usage:
    python3 kit/scripts/facts.py "React accessibility design system"   # keywords
    python3 kit/scripts/facts.py --file jobs/postings/acme.md [-k 12]   # a whole job posting
    python3 kit/scripts/facts.py --show checkout-redesign               # print facts by id
    python3 kit/scripts/facts.py --lint                                 # find facts missing fields
    python3 kit/scripts/facts.py --bank examples/maya/me/facts.md ...   # another fact bank

Output: ranked fact ids with status, score and the ready CV bullet (or the fact).
status: confirmed = the person said it; check = confirm before using; private = never name publicly.
"""
import argparse
import math
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STOP = set("a an and are as at be by for from has have in into is it its of on or that the this to was we were will "
           "with you your our they their who what when where how all any can about".split())
FIELDS = ("fact", "cv", "story", "where", "numbers")


def load(path):
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    facts = []
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        lines = block.strip().splitlines()
        f = {"id": lines[0].strip()}
        for line in lines[1:]:
            m = re.match(r"- (\w+): (.*)", line)
            if m:
                f[m.group(1)] = m.group(2)
        facts.append(f)
    return facts


def tokens(s):
    s = re.sub(r"\.js\b", "js", s.lower())
    return [t for t in re.findall(r"[\w+#/]+", s) if t not in STOP and len(t) > 1]


def doc_tokens(f):
    # Tags count double: they are the curated search terms.
    return tokens(" ".join([f.get("tags", "")] * 2 + [f.get(k, "") for k in FIELDS]))


def search(query, facts, k):
    docs = [doc_tokens(f) for f in facts]
    if not docs:
        return []
    avg = sum(map(len, docs)) / len(docs) or 1
    df = Counter(t for d in docs for t in set(d))
    q = set(tokens(query))
    scored = []
    for f, d in zip(facts, docs):
        tf = Counter(d)
        score = 0.0
        for t in q:
            if t in tf:
                idf = math.log(1 + (len(docs) - df[t] + 0.5) / (df[t] + 0.5))
                score += idf * tf[t] * 2.2 / (tf[t] + 1.2 * (0.25 + 0.75 * len(d) / avg))
        if score > 0:
            scored.append((score, f))
    return sorted(scored, key=lambda x: -x[0])[:k]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="*")
    ap.add_argument("--file")
    ap.add_argument("-k", type=int, default=10)
    ap.add_argument("--show", nargs="+")
    ap.add_argument("--lint", action="store_true")
    ap.add_argument("--bank", default=os.path.join(ROOT, "me", "facts.md"))
    a = ap.parse_args()
    facts = load(a.bank)
    if a.lint:
        for f in facts:
            missing = [x for x in ("when", "where", "tags", "status", "fact") if not f.get(x)]
            if missing or f.get("status") not in ("confirmed", "check", "private"):
                print(f"{f['id']}: missing {', '.join(missing) or 'nothing'}; status={f.get('status')}")
        print(f"{len(facts)} facts checked")
        return
    if a.show:
        for f in facts:
            if f["id"] in a.show:
                print(f"## {f['id']}")
                print("\n".join(f"- {k}: {v}" for k, v in f.items() if k != "id") + "\n")
        return
    query = " ".join(a.query) + (" " + open(a.file, encoding="utf-8").read() if a.file else "")
    results = search(query, facts, a.k)
    if not results:
        print("No matching facts. Either the bank is thin here (ask the person) or it is a real gap.")
    for score, f in results:
        flag = "" if f.get("status") == "confirmed" else f" [{f.get('status')}]"
        print(f"{score:5.1f}  {f['id']}{flag}  ({f.get('where', '')}, {f.get('when', '')})")
        print(f"       {f.get('cv') or f.get('fact')}")


if __name__ == "__main__":
    main()
