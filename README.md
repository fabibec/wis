# Open Questions in WCET Analysis of Knowledge-Graph-Based SOTIF Runtime Monitors

Seminar paper for *WSEM – Sichere Systeme* (OTH Regensburg).

**Paper:** [build/main.pdf](build/main.pdf) (source: [main.tex](main.tex), references: [references.bib](references.bib))

## Topic

Automated vehicles can use runtime monitors to catch hazards caused by
insufficiencies of the intended functionality (SOTIF, ISO 21448), for example
a pedestrian in an unusual costume that machine-learned perception misses.
Knowledge graphs let such a monitor reason about relations in a traffic scene,
such as a crosswalk occluded by a parked vehicle, instead of individual
detections. As a hard real-time task, however, the monitor needs a safe upper
bound on its worst-case execution time (WCET). Such bounds exist via maximum
object counts, but because loop counts and memory accesses depend on the
scene, they become loose.

The paper traces this looseness to control flow, hardware and algorithm,
reviews existing work on WCET of graph queries
(Burmester et al.; Búr et al.), and derives three open questions:

1. **OQ1, control flow:** tight loop bounds in an open environment, including
   a circular dependency: the timing bound rests on assumptions about the
   environment whose violation the monitor is meant to detect. Since size
   violations are detectable at runtime, they could serve as a signal that
   names the broken assumption, similar to mode changes in mixed-criticality
   systems.
2. **OQ2, hardware:** storing graph data so that cache analysis stays precise,
   also on multi-core processors.
3. **OQ3, algorithm:** a fragment of knowledge-graph reasoning that is
   expressive enough for SOTIF rules and still has bounded execution time.

## Repository layout

| Path | Contents |
|---|---|
| `main.tex`, `references.bib` | Paper source (Springer LNCS template) |
| `splncs04-unsort.bst` | LNCS bibliography style, references in order of citation |
| `build/` | Build output; only `main.pdf` is tracked |
| `tools/` | Literature search, see below |
| `task.pdf` | Seminar topics and requirements |
| `papers/`, `checkpoints/` | Local only (not tracked): source PDFs with text extracts, reading list, and earlier drafts |

## `tools/`

Material from the literature search that checked whether newer work fills the
gap the paper describes.

- **`tools_litsearch.py`**: queries the public [OpenAlex](https://openalex.org)
  API (no API key needed). It runs forward snowballing (works citing the seed
  papers, such as Búr et al. 2019/2021 and Westhofen et al. 2022), backward
  snowballing (references of the Viktor & Kiss 2026 survey) and a keyword
  search for 2021–2026, then keeps works whose title or abstract mentions
  timing terms (WCET, real-time, latency, …).

  ```sh
  python3 tools/tools_litsearch.py <out.json> <out.md>
  ```

- **`literatur_snowballing.md`**: the output of that script (254 unique works,
  55 related to timing).
- **`recherche_ergaenzung.md`**: hand-written notes from a supplementary search
  (German), sorting the hits by which part of the paper they relate to. Its
  OQ numbers refer to an earlier draft with more open questions.

## Building

```sh
latexmk -pdf main.tex
```

Output goes to `build/` (configured in `.latexmkrc`).
