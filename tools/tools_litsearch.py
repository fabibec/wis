"""Literature snowballing via the OpenAlex API (no API key, no personal data sent).

1. Forward snowballing: works citing the seed papers (Búr et al., etc.).
2. Backward snowballing: references of the Viktor & Kiss 2026 survey.
3. Keyword search 2021-2026.
Results are filtered for timing-related terms and written as Markdown.
"""
import json, re, sys, time, urllib.parse, urllib.request

API = "https://api.openalex.org"
UA = {"User-Agent": "litsearch-script/1.0"}

SEEDS_FORWARD = {
    "Búr & Varró 2019 (MODELS)": "10.1109/MODELS.2019.00007",
    "Búr et al. 2021 (TECS)": "10.1145/3471904",
    "Búr et al. 2020 (STTT, distributed queries)": "10.1007/s10009-019-00531-5",
    "Herter & Reineke 2009 (dyn. memory static)": None,  # resolved by title
    "Saxena et al. 2025 (abstract scene graphs)": None,
    "Westhofen et al. 2022 (A.U.T.O.)": "10.1109/OJITS.2022.3187247",
    "Viktor & Kiss 2026 (survey)": "10.3390/make8080251",
}
TITLE_LOOKUP = {
    "Herter & Reineke 2009 (dyn. memory static)": "Making Dynamic Memory Allocation Static to Support WCET Analyses",
    "Saxena et al. 2025 (abstract scene graphs)": "Abstract Scene Graphs: Formalizing and Monitoring Spatial Properties of Automated Driving Functions",
}
BACKWARD = {"Viktor & Kiss 2026 (survey)": "10.3390/make8080251"}
KEYWORD_QUERIES = [
    '"worst-case execution time" "graph query"',
    '"worst-case execution time" "knowledge graph"',
    '"worst-case execution time" ontology',
    '"worst-case execution time" "runtime monitor"',
    '"execution time" "scene graph" "automated driving"',
    '"real-time" "ontology reasoning" "automated driving"',
    '"timing guarantees" "knowledge graph"',
    '"bounded time" reasoning "safety-critical" ontology',
]
TIMING = re.compile(r"\b(wcet|worst[- ]case execution|execution time|real[- ]time|latency|timing|"
                    r"deadline|time[- ]bounded|bounded[- ]time|schedulab|predictab)", re.I)


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)
        except Exception as e:  # rate limit / transient
            time.sleep(2 * (attempt + 1))
            err = e
    print("FAILED", url, err, file=sys.stderr)
    return None


def abstract(w):
    inv = w.get("abstract_inverted_index")
    if not inv:
        return ""
    pos = sorted((p, word) for word, ps in inv.items() for p in ps)
    return " ".join(word for _, word in pos)


def work_by_doi(doi):
    return get(f"{API}/works/https://doi.org/{doi}")


def work_by_title(title):
    q = urllib.parse.quote(title)
    r = get(f"{API}/works?filter=title.search:{q}&per-page=3")
    return r["results"][0] if r and r.get("results") else None


def paged(url):
    out, cursor = [], "*"
    while cursor:
        r = get(f"{url}&per-page=200&cursor={cursor}")
        if not r:
            break
        out += r["results"]
        cursor = r["meta"].get("next_cursor")
        if not r["results"]:
            break
    return out


def rec(w, via):
    text = (w.get("title") or "") + " " + abstract(w)
    return {
        "id": w["id"], "title": w.get("title"), "year": w.get("publication_year"),
        "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
        "doi": w.get("doi"), "cited_by": w.get("cited_by_count"),
        "authors": ", ".join(a["author"]["display_name"] for a in w.get("authorships", [])[:4]),
        "abstract": abstract(w), "timing": bool(TIMING.search(text)), "via": [via],
    }


def main(out_md, out_json):
    found = {}

    def add(w, via):
        if w["id"] in found:
            found[w["id"]]["via"].append(via)
        else:
            found[w["id"]] = rec(w, via)

    seeds = {}
    for name, doi in SEEDS_FORWARD.items():
        w = work_by_doi(doi) if doi else work_by_title(TITLE_LOOKUP[name])
        if not w:
            print("seed not found:", name, file=sys.stderr); continue
        seeds[name] = w
        cites = paged(f"{API}/works?filter=cites:{w['id'].split('/')[-1]}")
        print(f"{name}: {len(cites)} citing works", file=sys.stderr)
        for c in cites:
            add(c, f"cites {name}")

    for name, doi in BACKWARD.items():
        w = seeds.get(name) or work_by_doi(doi)
        refs = w.get("referenced_works", []) if w else []
        print(f"{name}: {len(refs)} references", file=sys.stderr)
        for i in range(0, len(refs), 50):
            ids = "|".join(r.split("/")[-1] for r in refs[i:i + 50])
            r = get(f"{API}/works?filter=openalex:{ids}&per-page=50")
            for c in (r or {}).get("results", []):
                add(c, f"referenced by {name}")

    for q in KEYWORD_QUERIES:
        r = get(f"{API}/works?search={urllib.parse.quote(q)}&filter=from_publication_date:2021-01-01&per-page=25")
        n = 0
        for c in (r or {}).get("results", []):
            add(c, f"keyword {q}"); n += 1
        print(f"keyword {q}: {n}", file=sys.stderr)

    items = sorted(found.values(), key=lambda x: (-(x["timing"]), -(x["year"] or 0)))
    json.dump(items, open(out_json, "w"), indent=1, ensure_ascii=False)
    with open(out_md, "w") as f:
        f.write("# Literature snowballing results (OpenAlex)\n\n")
        f.write(f"Total unique works: {len(items)}; timing-related: {sum(i['timing'] for i in items)}\n\n")
        for i in items:
            if not i["timing"]:
                continue
            f.write(f"## {i['title']} ({i['year']})\n- {i['authors']} | {i['venue']} | {i['doi']} | cited by {i['cited_by']}\n")
            f.write(f"- via: {'; '.join(sorted(set(i['via'])))}\n")
            if i["abstract"]:
                f.write(f"- {i['abstract'][:700]}\n")
            f.write("\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
