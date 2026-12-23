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

## Paper 1 — full abstract draft v1 (~2,700 chars)

**Title:** How a Planned Language Adapts: Diachronic Register Variation in a
Multi-Era Esperanto Corpus

**Abstract (draft v1, 2026-12-17):**

Esperanto's 140-year history is a natural experiment in language adaptation:
a fully regular agglutinative grammar, a closed set of productive affixes,
and a speech community whose written register shifted from literary prose to
encyclopaedic and technical web text. We assemble a multi-era corpus —
early-1900s literary and foundational classics (Zamenhof's Originala
Verkaro, the Fundamento, Krestomatio, translated classics; 206k words) and
contemporary Wikipedia-derived text (primary sample 65k words plus a
disjoint 706k-word validation cohort) — and measure the
derivational profile of each era per 10,000 words, using pattern-based
counts of the core productivity devices (mal-, -ig-, -iĝ-, -ejo, -isto,
-eco, -ulo) and long compounds. Three findings emerge. (1) Affix-usage profiles are register-sensitive, not
stable: prefixal negation with mal- is 2.1× more frequent in early literary
text (148.5 vs 70.0 per 10k words, non-overlapping 95% bootstrap
intervals) — evidence that individual affixes drift independently rather
than as a block. (2) Compensatory compounding: long compounds (≥14 characters) are
3.6× more frequent in web-era text (16.2 [95% CI 12.9–19.7] vs 58.7
[52.3–65.6] per 10k words), suggesting that technical vocabulary expansion
is realised predominantly through compounding rather than through the
classical affix system, consistent with borrowing-averse community norms.
(3) The negation prefix mal- shows the largest single decline (148.5 vs
70.0 per 10k words, non-overlapping intervals), while several suffixes
(-ejo, -isto, -eco) hold steady or rise in encyclopaedic register —
derivational change is affix-specific, not a global shift away from
affixation. Bootstrap resampling over files yields non-overlapping 95%
intervals for the mal- and compound contrasts; results are unchanged when
religious texts are excluded from the literary era, and the web-era
contrasts are confirmed on an extended validation cohort of 300 Wikipedia
articles (706k words) distinct from the primary sample. We frame these measurements against the background of the
language's design ideology — maximal regularity, a priori derivation — and
argue that planned languages offer a uniquely controlled setting for
studying derivational productivity change: no sound change, no irregular
paradigm drift, so all observed variation is attributable to register and
community dynamics. The corpus, era labels, and counting patterns are
released for replication. [Analysis: complete — bootstrap CIs, register
sensitivity, and extended-cohort validation done; full paper drafting
remains.]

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
