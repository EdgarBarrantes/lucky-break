"""Search the fact bank (me/facts.md): tiny BM25 retrieval, no dependencies.

Usage:
    python3 kit/scripts/facts.py "React accessibility design system"   # keywords
    python3 kit/scripts/facts.py --file jobs/postings/acme.md [-k 12]   # a whole job posting
    python3 kit/scripts/facts.py --show checkout-redesign               # print facts by id
    python3 kit/scripts/facts.py --lint                                 # find facts missing fields
    python3 kit/scripts/facts.py --bank examples/maya/me/facts.md ...   # another fact bank

Works with postings and facts in English, Spanish, French, German, Italian, Portuguese or Dutch (stop words and
accents are handled).
The field names in facts.md stay English (when, where, tags, status, fact, cv, story, numbers); values can be in any language.

Output: ranked fact ids with status, score and the ready CV bullet (or the fact).
status: confirmed = the person said it; check = confirm before using; private = never name publicly.
"""
import argparse
import math
import os
import re
import sys
import unicodedata
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Common words that say nothing about a skill. To add a language, add one more string here.
STOP_WORDS = {
    "en": "a an and are as at be by for from has have in into is it its of on or that the this to was we were will "
          "with you your our they their who what when where how all any can about",
    "es": "el la los las un una unos unas y o u e de del al a en con por para que se su sus es son fue ser como "
          "mas pero no si lo le les nos nosotros vosotros ustedes usted tu tus mi mis este esta estos estas "
          "ese esa entre sobre sin muy tambien donde cuando quien cual todo todos toda todas puede hay ha han",
    "fr": "le la les un une des du de d l et ou a au aux en dans par pour que qui ne pas se sa son ses ce cet cette "
          "ces est sont etre avoir avez avons nous vous ils elles il elle on je tu mon ma mes ton ta tes notre "
          "nos votre vos leur leurs sur avec sans plus mais comme tout tous toute toutes chez ou dont y",
    "de": "der die das den dem des ein eine einen einem einer eines und oder aber als auch auf aus bei bis durch "
          "fur gegen in im ist sind war waren wird werden wurde mit nach nicht nur um von vor zu zum zur uber "
          "unter wir sie ihr ihre ihren sich es er ich du ihnen wo wie was wer dass dies diese dieser alle kann",
    "it": "il lo la i gli le un uno una e ed o di del dello della dei degli delle a al allo alla ai agli alle da dal "
          "dalla in nel nella nei negli nelle con su sul sulla per tra fra che chi cui non si come ma se anche "
          "sono era ero essere ha hanno avere noi voi loro io tu lui lei mio mia miei tuo tua suo sua nostro vostro "
          "questo questa questi queste quello quella tutto tutti tutte molto dove quando",
    "pt": "o a os as um uma uns umas e ou de do da dos das em no na nos nas com por para que se como mas nao "
          "ao aos pelo pela pelos pelas entre sobre sem muito tambem onde quando quem qual todo todos toda todas "
          "pode ha foi ser sao era tem tinha nos voces eles elas ele ela eu tu meu minha meus minhas seu sua seus "
          "suas nosso este esta estes estas esse essa isso isto",
    "nl": "de het een en of van in op aan met voor door naar bij uit over onder tot als dan dat die dit deze "
          "is zijn was waren wordt worden werd heeft hebben had niet geen wel ook maar om te er we wij jij je "
          "u ze zij hij ik mijn onze uw hun haar zijn alle veel waar wanneer wie wat hoe kan kunnen",
}
KEEP_SHORT = {"c", "r"}  # one-letter programming languages


def fold(s):
    """Lowercase and drop accents, so 'Formación' matches 'formacion' and 'Straße' matches 'strasse'."""
    s = unicodedata.normalize("NFKD", s.casefold())
    return "".join(c for c in s if not unicodedata.combining(c))


STOP = {fold(w) for words in STOP_WORDS.values() for w in words.split()}
FIELDS = ("fact", "cv", "story", "where", "numbers")


def read_text(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            return f.read()
    except FileNotFoundError:
        sys.exit(f"File not found: {path}")
    except UnicodeDecodeError:
        sys.exit(f"{path} is not saved as UTF-8 text. Re-save it as UTF-8 and try again.")


def load(path):
    text = read_text(path)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    facts = []
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        lines = block.strip().splitlines()
        if not lines:
            continue
        f = {"id": lines[0].strip()}
        for line in lines[1:]:
            m = re.match(r"\s*[-*] (\w+):\s*(.*)", line)
            if m:
                f[m.group(1).lower()] = m.group(2).strip()
        facts.append(f)
    return facts


def tokens(s):
    s = re.sub(r"\.js\b", "js", fold(s))  # node.js -> nodejs
    return [t for t in re.findall(r"[\w+#/]+", s) if t not in STOP and (len(t) > 1 or t in KEEP_SHORT)]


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
    for stream in (sys.stdout, sys.stderr):  # accents must not crash a Windows console
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    facts = load(a.bank)
    if a.lint:
        for f in facts:
            missing = [x for x in ("when", "where", "tags", "status", "fact") if not f.get(x)]
            if missing or f.get("status") not in ("confirmed", "check", "private"):
                print(f"{f['id']}: missing {', '.join(missing) or 'nothing'}; status={f.get('status')}")
        ids = [f["id"] for f in facts]
        for i in sorted({i for i in ids if ids.count(i) > 1}):
            print(f"{i}: appears more than once")
        print(f"{len(facts)} facts checked")
        return
    if a.show:
        for f in facts:
            if f["id"] in a.show:
                print(f"## {f['id']}")
                print("\n".join(f"- {k}: {v}" for k, v in f.items() if k != "id") + "\n")
        for missing in [i for i in a.show if i not in {f["id"] for f in facts}]:
            print(f"No fact with id {missing}")
        return
    query = " ".join(a.query) + (" " + read_text(a.file) if a.file else "")
    if not query.strip():
        ap.error("give some keywords, or --file with a job posting")
    results = search(query, facts, a.k)
    if not results:
        print("No matching facts. Either the bank is thin here (ask the person) or it is a real gap.")
    for score, f in results:
        flag = "" if f.get("status") == "confirmed" else f" [{f.get('status')}]"
        print(f"{score:5.1f}  {f['id']}{flag}  ({f.get('where', '')}, {f.get('when', '')})")
        print(f"       {f.get('cv') or f.get('fact')}")


if __name__ == "__main__":
    main()
