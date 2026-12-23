# CL2027 abstract drafts (drafted 2026-12-15; ≤3,000 chars each incl. references)

## Paper 3 — full abstract draft v1 (~2,550 chars)

**Title:** Surface Fluency Without Semantic Depth: Judging Machine-Generated
Esperanto with a Corpus-Built Morphological Analyser

**Abstract (draft v1, 2026-12-15):**

Esperanto, a planned language with fully regular, productive agglutinative
morphology, is an unusually clean testbed for measuring how large language
models (LLMs) handle productive word formation: nearly any content root
combines with a closed set of affixes (-ig-, -iĝ-, -ejo, -isto, mal-, ...),
so well-formed-looking but semantically wrong derivations are easy to
produce and hard to detect. We present a corpus-based evaluation pipeline
for machine-generated Esperanto and apply it to three LLM arms
(Google gemini-3.7-flash, Zhipu glm-5.3-flash, and an Anthropic claude-haiku
variant), each generating 12 fixed prose tasks (narrative, expository,
dialogue, and a derivation-forcing prompt). Our lexical metric is built from
a 47,754-entry corpus-driven Esperanto dictionary: roots, stems and regular
compounds extracted from a 13.3M-word curated corpus spanning 1900s
literature, Wikipedia, and community text. (1) Against this metric, all
three arms score 98.4–98.8% recognised tokens — above both a matched modern
encyclopaedic baseline (91.8%) and a literary baseline (88.0%) — showing
that surface lexical-morphological fluency is effectively saturated in
current LLMs even for a low-resource planned language. (2) A strict
proofreader-judge pass over the same texts finds 2.9–4.4 substantive errors
per text, of which 33 (≈23%) are productive-affix misuses: causatives where
plain verbs are required (helpigi, movigas, kreigas), over-derivations
(gajigema), and voice/valence confusions (miksiĝas with a direct object).
Notably, affix-misuse errors are morphologically well-formed and therefore
invisible to the lexical scorer: morphological well-formedness and semantic
correctness dissociate. (3) Because LLM-judged error rates are themselves
uncertain, we run three independent judge models spanning two vendors
(GLM-5.3, GLM-5.3-flash, Claude-haiku-3.5). The two same-family judges agree
moderately (Pearson r = 0.74) and disagree on the winner; the
vendor-independent judge flags ~60% fewer errors and its per-text agreement
with either GLM judge is near zero (r ≤ 0.27). Rank order is judge-identity
dependent: the arm sharing a vendor with the strongest judge ranks first
under it but last under both independent judges, indicating vendor-linked
judge bias; no absolute error rate is stable across judges. We conclude
that for morphologically productive languages, corpus-built lexicons
reliably certify surface fluency, but the discriminative evaluation target
shifts to the semantics of productive derivation, and LLM-judged error
counts must themselves be validated — judge-panel disagreement is not noise
but a measurable evaluation-theoretic result. We release prompts,
generations, all three judge outputs, dictionary, and scorer.

**Status:** all three judge passes complete (36 texts × 3 judges);
numbers final. esp-kul closed.

---

## Paper 1 — sketch (~600 chars)

**Title (working):** How a Planned Language Adapts: Diachronic Register
Variation in a 13M-Word Esperanto Corpus

Esperanto's 140-year history is a natural experiment in language adaptation.
We assemble a multi-source corpus spanning 1900s literary classics
(Originala Verkaro, Vallienne), mid-century textbooks and translations, and
contemporary Wikipedia/community text, and measure lexical innovation,
affix productivity, and recognisable-vocabulary rates per era using a
corpus-derived dictionary of 47.7k entries. Preliminary results show stable
core grammar with strong register-driven lexical drift and rising
compound/derivation density in web-era text. [Analysis in progress.]

---

## Paper 2 — full abstract draft v1 (~2,850 chars)

**Title:** Review-Arbitrated Corpus Mining: Building a Citation-Verified
Dictionary for a Constructed Language

**Abstract (draft v1, 2026-12-17):**

Large constructed-language communities lack the lexicographic infrastructure
of natural languages: no academy-maintained large dictionary reflects actual
usage, and machine-readable lexical resources lag decades behind the text
record. We present a corpus-driven lexicography pipeline that mines,
verifies, and human-arbitrates dictionary entries at scale, applied to
Esperanto. Candidates are extracted from an aligned corpus of early-1900s
literature and contemporary Wikipedia (~13M words) via morphological
decomposition with an affix-aware stemmer, then queued in tiers by evidence
strength (multi-source literary citation > single-source > Wikipedia-only).
Each batch is reviewed by a human arbiter with explicit rejection classes
(foreign borrowings, inflected forms mis-parsed as roots, names, scanning
errors, misspellings), and every accepted entry carries machine-verified
grammatical citations resolvable back to corpus lines (45/45 verification
passes). The result is a 47,754-entry dictionary with zero duplicate
headwords, of which ~20,300 entries (~43%) were added by the pipeline's
later batches — evidence that systematic mining of even a modest corpus
yields lexical coverage no curated resource currently offers. We document
the quality-control findings that generalise beyond Esperanto: (1) rejection
rates rise monotonically with candidate rank, giving a principled stopping
rule (we halt at ~15% rejects); (2) word-formation ambiguity (incorrect
root/affix splits) is the dominant systematic error and is best handled by
post-hoc override lists rather than improved automatic segmentation; (3)
single-source literary evidence saturates as a filter once high-frequency
candidates are exhausted, and multi-source or cross-register evidence is
required to keep precision stable. The full pipeline is seeded and
re-run-stable: every batch can be regenerated bit-identically for audit. We
release the dictionary, mining code, review verdicts, and per-entry
citations.
