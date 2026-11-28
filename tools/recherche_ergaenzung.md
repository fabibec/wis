# Ergänzende Recherche: WCET für KG-basierte SOTIF-Monitore (17.11.2026)

Ergebnis vorab: Es gibt **keine** Arbeit, die WCET-Garantien für Ontologie-/KG-basierte
Monitore im automatisierten Fahren liefert. Das bestätigt die Lücke im Paper.
Die Treffer unten füllen einzelne Teilaspekte.

## A) Direkt verwendbar (passt zu einer OQ im Paper)

| # | Quelle | Kernaussage | Wo im Paper |
|---|--------|-------------|-------------|
| 1 | Chen, J.-R., Cheng, A.M.K.: *Response Time Analysis of EQL Real-Time Rule-Based Systems.* IEEE TKDE 7(1), 26–43 (1995). DOI 10.1109/69.368520 | Ob ein Regelprogramm in beschränkter Zeit terminiert, ist bei unendlichen Domänen **unentscheidbar** und bei endlichen Domänen **PSPACE-hart** (Ergebnis von Mok). Lösung: syntaktische/semantische Einschränkungen der Regeln, die beschränkte Antwortzeit garantieren. | **OQ4**: zeigt, dass das Problem für Regeln seit 30 Jahren bekannt ist; offen ist die Übertragung auf OWL/KG-Regeln. |
| 2 | Amari, Y. et al.: Embedded-Reasoning über Ontologien in der Avionik (Thales/LAAS), ESWC 2024 (PhD-Symposium bzw. Poster/Demo – **Titel/Track vor dem Zitieren prüfen**) | Ontologie-Reasoning auf eingebetteter Hardware; Ziel ist eine *deterministische, beschränkte* Reasoning-Zeit. In Tests wurde ein 1-s-Limit teils mit nicht-deterministischem Timing überschritten. | **OQ4**: Beleg aus einer Nachbardomäne, dass Timing von OWL-Reasoning in der Praxis ein offenes Problem ist; nur gemessen, keine WCET. |
| 3 | de Grancey et al., ESWC 2023 („Towards …“, gleicher Kontext) | Gemessene Ausführungszeiten gegen 1000-ms-Anforderung; Varianz/Überschreitung als offene Herausforderung. | **OQ4**, optional |
| 4 | Peeck, J., Schlatow, J., Ernst, R.: *Online Latency Monitoring of Time-Sensitive Event Chains in Safety-Critical Applications.* DATE 2021. DOI 10.23919/DATE51398.2021.9474109 | End-to-End-Latenz in Autoware.Auto ist nicht statisch garantiert; Lösung: Online-Überwachung von Deadline-Segmenten, Reaktion auf Verletzungen. | **OQ3/OQ6**: Vorbild für die Idee „WCET-Scope zur Laufzeit überwachen“ und für die End-to-End-Kette Perception → KG → Monitor. |
| 5 | Búr, M.: *Query-Based Runtime Monitoring in Real-Time and Distributed Systems.* PhD-Thesis, McGill University (2021) | Fasst 2019/2021 zusammen, zusätzlich verteilte Queries. Laut Zusammenfassung: Wird das Laufzeitmodell größer als zur Designzeit angenommen, werden konservative Schranken aus Laufzeitstatistiken neu berechnet. | **OQ3**: Diese Rückfalllösung sollte im Paper genannt werden (macht die Argumentation fairer). |
| 6 | Búr, M., Szilágyi, G., Vörös, A., Varró, D.: *Distributed graph queries over models@run.time for runtime monitoring of cyber-physical systems.* STTT 22, 79–102 (2020). DOI 10.1007/s10009-019-00531-5 | Verteilte Queries mit zeitgesteuertem Protokoll; keine WCET-Garantie für die verteilte Auswertung. | **OQ6** |

## B) Hintergrund (nur bei Bedarf)

- **Herter, Reineke** – zwei Ansätze für dynamischen Speicher: (a) *Making dynamic memory allocation static* (WCET'09, bereits zitiert), (b) **CAMA** – cache-bewusster Allokator mit konstanter Laufzeit (ECRTS 2011 – vermutlich als Herter, Backes, Haupenthal, Reineke; Metadaten prüfen). Passt als Ergänzung zu TLSF in **OQ1**.
- **Cazorla et al.: *Probabilistic Worst-Case Timing Analysis: Taxonomy and Comprehensive Survey.*** ACM CSUR 52(1) (2019). Unterscheidet ausdrücklich Variabilität durch **Eingabedaten** vs. Pfade. Alternative oder Ergänzung zu Davis & Cucu-Grosjean in **OQ7**.
- **Haupt (STATUS, RPTU Kaiserslautern):** Ontologie- und regelbasierte Risikobewertung zur Laufzeit für HAV, ohne Zeitgarantien. Wäre ein weiterer Beleg in Abschnitt 3 („KG-Ansätze ohne Timing-Garantie“).

## C) Nicht relevant
RORS (Spark-Batch-Reasoning), Cache-Coloring-Paper, allgemeine Compendium-/Industrieartikel.

## Quellen
- https://marussy.com/papers/tecs21.pdf
- https://imbur.github.io/phd/marton-bur-thesis.pdf
- https://link.springer.com/content/pdf/10.1007/s10009-019-00531-5.pdf
- https://core.ac.uk/download/62914909.pdf
- https://www.rw.cdl.uni-saarland.de/people/jherter/private/papers/camaecrts08.pdf
- https://2024.eswc-conferences.org/wp-content/uploads/2024/05/77770333.pdf
- https://2024.eswc-conferences.org/wp-content/uploads/2024/04/ESWC_2024_paper_231.pdf
- https://2023.eswc-conferences.org/wp-content/uploads/2023/05/paper_Grancey_2023_Towards.pdf
- https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/24488805
- https://search.isc.ac/inventory/49/1247287.htm
- https://past.date-conference.com/proceedings-archive/2021/html/1497.html
- https://research.unipd.it/retrieve/e14fb26c-d887-3de1-e053-1705fe0ac030/3301283.pdf
- https://kluedo.ub.rptu.de/frontdoor/index/index/docId/8599
