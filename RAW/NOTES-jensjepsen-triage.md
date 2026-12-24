# jensjepsen HF dataset family — licence triage (esp-aor)

Triage date: 2026-12-24. Method: HF API card tags + README prose licence
scan for all 34 `jensjepsen/esperanto-*` sets; upstream licence lookup via
HF API for the underlying datasets. Result: **only 2 of 34 EO sets declare
a licence** (`boolq-questions` MIT, `mt-parallel-v13` MIT). Everything else
is undeclared → per lane licence gate (esp-u3i/esp-7nj/esp-9c0), no
ingestion into RAW/CORPUS until resolved.

## USE — declared licence, ingest-eligible (with provenance blob on ingest)

| set | card licence | upstream | notes |
|---|---|---|---|
| mt-parallel-v13 | MIT | — | EN<->EO parallel; supersedes `mt-parallel` |
| boolq-questions | MIT | BoolQ = CC-BY-SA-3.0 | licence conflict card vs upstream — resolve before redistribution; eval-use OK |

## EVAL-USE LEADS — upstream licence permissive/restrictive-compatible, EO card undeclared

| set | upstream licence | verdict |
|---|---|---|
| mmlu | MIT (cais/mmlu) | eval-use lead; ask author to declare EO card licence |
| gsm8k | MIT (openai/gsm8k) | eval-use lead |
| arc | CC-BY-SA-4.0 | eval-use lead (share-alike applies to derived sets) |
| squad | CC-BY-SA-4.0 | eval-use lead (share-alike) |
| orca-math / orca-math-full | MIT (microsoft/orca-math) | SFT/eval lead |
| sciq | CC-BY-NC-3.0 (allenai/sciq) | eval-use ONLY (NC — never redistribute in hosted dataset) |
| triviaqa | unknown upstream | eval-use only — existing decision per esp-9c0 stands |

## HOLD — EO card undeclared + upstream unknown/NC; no ingestion

| set | reason |
|---|---|
| alpaca-cleaned, alpaca-distill | upstream Alpaca CC-BY-NC-4.0; EO card undeclared; research-use possible but record NC constraint |
| sft-atomic-icl, sft-atomic-qa, sft-creative, sft-dolly, sft-factoid, sft-morphology-icl, sft-quantity-reasoning, sft-wikidata-icl | undeclared; sft-dolly upstream dolly-15k = CC-BY-SA-3.0 (share-alike) |
| gutenberg | undeclared card; texts likely PD but provenance unverified |
| hplt, hplt-filtered | undeclared; HPLT upstream licence not confirmed from card |
| piqa | upstream `unknown` (ybisk/piqa) — cannot clear |
| metamath-gsm | upstream metaeval/metamathqa-50k not publicly retrievable (401) |
| balanced-copa, arithmetic-cot, factoids, sentences, wiki-gaps, word-problems v1–v3 | undeclared, upstream unmapped |

## DISMISS

| set | reason |
|---|---|
| mt-parallel (v1) | undeclared; superseded by mt-parallel-v13 (MIT) |

## Note on existing local copy

`RAW/hf-jensjepsen-mt-parallel` (5M rows) was pulled **before** this
triage; it corresponds to the undeclared `mt-parallel` v1. Recommend either
re-scoping local use to `mt-parallel-v13` (MIT) or documenting a rationale
on the RAW ledger for the existing copy.

## Danish family

`jensjepsen/danish-*` (~66 sets) is out of lane scope (not EO); noted only
in passing. Same author undeclared-licence pattern applies.
