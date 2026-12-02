# Benchmark Half-Life

How long does a benchmark stay useful, and how much attention does it get? A survival analysis of benchmark saturation, with an attention comparison, paired with [Benchmarks' First Exam](https://github.com/ktwu01/benchmark-first-exam).

Benchmarks' First Exam says what a benchmark tests (its level). This paper says how long a benchmark lasts and who notices it (its dynamics).

## Questions

1. **Half-life.** How long until the best reported score on a benchmark closes half of the remaining gap to the ceiling? Does that time depend on the benchmark's level on Benchmarks' First Exam (BFE 1.0, L0-L12)?
2. **Attention.** Do benchmarks at higher levels get more attention than benchmarks at L0-L2?

## Data

Every number comes from [Benchmark Radar v0.16.0](https://github.com/ktwu01/benchmark-radar/releases/tag/v0.16.0) and the BFE 1.0 labels for that release. Records are joined only by exact identifiers (benchmark ID, repository, dataset ID), never by similar names.

- **Half-life:** the dated model scores in the v0.16.0 catalog.
- **Attention:** GitHub stars from `data/release_repos.yml` (1,133 repositories), and Hugging Face likes and downloads.

## Method: half-life

Survival analysis, not curve fitting.

- **Event:** the best reported score first closes half of the gap between the first reported score and the ceiling.
- **Censoring:** a benchmark that never reaches the event is right-censored at its last dated score. Most benchmarks will be censored. The method handles this, and the censored share is itself a result.
- **Models:** Kaplan-Meier curves by level band, and a Cox proportional hazards model with level as a covariate. Controls: number of reported results (a proxy for popularity and attempts), domain, and the year the benchmark appeared.
- **Ceiling:** the published human baseline where one exists, otherwise a fitted ceiling. A benchmark with no definable ceiling is dropped and counted, never silently excluded.
- **Dates:** many catalog score dates are model release dates, not test dates. This is stated as a limitation, with a sensitivity check on the subset where real evaluation dates exist.

## Method: attention

- Compare attention by level band (L0-L2, L3-L5, L6-L8), not by single level. On the BFE 1.0 labels, 3,165 new benchmarks have a level; 136 of them have a GitHub repository URL and 992 are Hugging Face records.
- v0.16.0 checked stars once, so attention is a level on one date, not a growth rate.
- Earlier Benchmark Radar findings on star concentration, the paper-link effect and one-day repositories ([#1130](https://github.com/ktwu01/benchmark-radar/issues/1130) to [#1133](https://github.com/ktwu01/benchmark-radar/issues/1133)) are recomputed on v0.16.0 and cited as context.

## Gate before writing

Run these counts first.

- **Half-life:** count the benchmarks with at least 5 dated best scores over at least 6 months, each matched to a level by exact benchmark ID. 50 or more: full paper. 30 to 49: paper plus case studies. Under 30: do not write the half-life part.
- **Attention:** count levelled benchmarks with an attention signal in each level band.
- If neither gate passes, stop.

## Venue

SciEval, the 1st Workshop on the Science of Evaluation at ICLR 2027: non-archival, 4-8 pages, submission deadline February 1, 2027 (tentative).

## Saturation audit

`scripts/saturation_audit.py` checks which near-ceiling best scores repeat under one test version and one protocol. A half-life series must hold those fixed. For 8 benchmarks (AIME, Arena-Hard, DeepSearchQA, HMMT, MATH-500, MathVision, SWE-bench Verified, tau2-bench), it compares the raw best score with the best score of a setup that repeats on at least two dates. The output is `evidence/saturation-audit.json`. The script moved here from Benchmark Radar, which no longer uses it.

Regenerate or check it from a clean Benchmark Radar v0.16.0 checkout with its dependencies installed:

```bash
python scripts/saturation_audit.py /path/to/benchmark-radar-v0.16.0
python scripts/saturation_audit.py /path/to/benchmark-radar-v0.16.0 --check
python -m pytest -q tests
```

At v0.16.0, no raw best score repeats under its own setup. Four benchmarks have a repeated setup, and for three of those (AIME, Arena-Hard, SWE-bench Verified) the repeated setup is more than 5 points from the ceiling.
