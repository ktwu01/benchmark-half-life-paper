# Benchmark Half-Life

How long does a benchmark stay useful? A survival analysis of benchmark saturation, paired with Benchmarks' First Exam.

**Benchmark half-life: updated design (Dec 1, 2026)**

Pairing: the Levels paper (Benchmarks' First Exam) says what a benchmark tests, its structure. This paper says how long a benchmark stays useful, its dynamics. Target venue: SciEval, the 1st Workshop on the Science of Evaluation at ICLR 2027 (non-archival, 4-8 pages, submit by Feb 1, 2027), submitted alongside Benchmarks' First Exam. Both papers use Benchmark Radar v0.16.0, so under double-blind review each must stand alone and not reveal the authors.

Question: how long until the best reported score on a benchmark closes half of the remaining gap to the ceiling, and does that time depend on the benchmark's level under Benchmarks' First Rubric 1.0 (L0-L12)?

Method: survival analysis, not curve fitting.
- Event: the best reported score first closes half of the gap between the first reported score and the ceiling.
- Benchmarks that never reach the event are right-censored at their last dated score. Most benchmarks will be censored; the method handles that, and it is a finding in itself.
- Kaplan-Meier curves by level band, and a Cox proportional hazards model with level as a covariate. Controls: number of reported results (a proxy for popularity and attempts), domain, and the year the benchmark appeared.
- Ceiling: a fitted ceiling, or the published human baseline where one exists. A benchmark with no definable ceiling is dropped and counted, never silently excluded.
- Dates: many score dates in the catalog are model release dates, not test dates. State this as a limitation, and run a sensitivity check on any subset where real evaluation dates can be identified.

Gate before writing (run this first):
- Count the benchmarks in Benchmark Radar v0.16.0 with at least 5 dated best scores spanning at least 6 months, each matched to a level by exact benchmark ID.
- 50 or more qualifying benchmarks: full paper. 30 to 49: paper plus case studies. Under 30: stop, do not write it.
- Run the quick level-versus-half-life analysis BEFORE both papers go to SciEval together. If level does not predict half-life, decide at that point whether the two papers still belong at the same venue, since the same reviewers may see both.

Data: dated model scores in the Benchmark Radar v0.16.0 catalog, matched to levels by exact ID.
