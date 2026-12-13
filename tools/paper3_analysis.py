#!/usr/bin/env python3
"""Paper-3 (CL2027) analysis: score GEN/ rounds against the CORPUS baseline.

Per arm and per baseline sample:
  - known%  : DICT-recognised token rate (tools/score_esperanto_text scorer)
  - affix productivity: share of recognised tokens whose stem required
    affix-stripping or compounding (productive-morphology usage)
  - error taxonomy of unrecognised tokens:
      proper_noun (capitalised mid-text / all-caps-ish),
      compound_candidate (splits into known roots after fuzzy strip),
      foreign (no EO ending after stripping),
      unknown_root (looks EO but root not in DICT)

Writes GEN/analysis.json and prints a summary table.
"""
import glob
import json
import os
import random
import statistics
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from score_esperanto_text import (TOKEN, load_vocabulary, recognised,
                                  strip_affixes)

AFFIXES = ['mal', 'ne', 'ge', 'bo', 'ek', 'el', 're', 'dis', 'for', 'pra',
           'eg', 'et', 'ar', 'er', 'ej', 'ec', 'aĵ', 'ist', 'ul', 'in',
           'id', 'ig', 'iĝ', 'em', 'ind', 'ebl', 'estr', 'uj', 'op', 'obl']
ENDINGS = ['ajn', 'ojn', 'aj', 'oj', 'an', 'on', 'en', 'as', 'is', 'os', 'us',
           'ad', 'a', 'o', 'e', 'i', 'u', 'n', 'j']


def classify_unknown(token, roots, words):
    """Bucket one unrecognised token."""
    if token[0].isupper():
        return 'proper_noun'
    stem = strip_affixes(token.lower(), roots)
    if stem in roots or stem in words:
        return 'scorer_miss'
    for cut in range(3, len(stem) - 2):
        if stem[:cut] in roots and stem[cut:] in roots:
            return 'compound_candidate'
    if stem != token.lower():
        return 'unknown_root'
    if not any(token.lower().endswith(e) for e in ENDINGS):
        return 'foreign'
    return 'unknown_root'


def productive(token, roots):
    """True if the token needed a productive affix/compound to analyse."""
    low = token.lower()
    if low in roots:
        return False
    for a in AFFIXES:
        if (low.startswith(a) or low.endswith(a)) and len(low) > len(a) + 2:
            if strip_affixes(low, roots) in roots or low in roots:
                return True
    for cut in range(3, len(low) - 2):
        if low[:cut] in roots and low[cut:] in roots:
            return True
    return False


def analyse_text(text, roots, words):
    tokens = [t for t in TOKEN.findall(text) if len(t) > 1]
    if not tokens:
        return None
    ok = [t for t in tokens if recognised(t, roots, words)]
    bad = [t for t in tokens if t not in ok]
    classes = Counter(classify_unknown(t, roots, words) for t in bad)
    prod = sum(1 for t in ok if productive(t, roots))
    return {
        'tokens': len(tokens),
        'known_pct': 100.0 * len(ok) / len(tokens),
        'productive_pct': 100.0 * prod / len(tokens),
        'unknown_classes': dict(classes),
    }


def aggregate(files, roots, words):
    per_file = []
    cls_total = Counter()
    for f in files:
        text = open(f, encoding='utf-8', errors='replace').read()
        r = analyse_text(text, roots, words)
        if r:
            r['file'] = os.path.relpath(f, ROOT)
            per_file.append(r)
            cls_total.update(r['unknown_classes'])
    known = [r['known_pct'] for r in per_file]
    prod = [r['productive_pct'] for r in per_file]
    return {
        'files': len(per_file),
        'tokens': sum(r['tokens'] for r in per_file),
        'known_pct_mean': statistics.mean(known) if known else None,
        'known_pct_median': statistics.median(known) if known else None,
        'known_pct_min': min(known) if known else None,
        'productive_pct_mean': statistics.mean(prod) if prod else None,
        'unknown_classes_total': dict(cls_total),
        'per_file': per_file,
    }


def main():
    roots, words = load_vocabulary()
    out = {}
    for arm in sorted(os.listdir(os.path.join(ROOT, 'GEN'))):
        if arm in ('baseline_wp_sample', 'judgments', 'analysis.json',
                   'manifest.jsonl'):
            continue
        d = os.path.join(ROOT, 'GEN', arm)
        if not os.path.isdir(d):
            continue
        files = sorted(glob.glob(os.path.join(d, '*.txt')))
        if files:
            out[arm] = aggregate(files, roots, words)

    # Corpus baseline: ~50 random snippets of 120-160 words.
    corpus_files = sorted(glob.glob(os.path.join(ROOT, 'CORPUS', '*.txt')))
    random.seed(2027)
    baseline = []
    for f in random.sample(corpus_files, min(50, len(corpus_files))):
        words_list = open(f, encoding='utf-8', errors='replace').read().split()
        if len(words_list) < 140:
            continue
        start = random.randrange(0, len(words_list) - 130)
        baseline.append(' '.join(words_list[start:start + 130]))
    tmp = []
    for i, text in enumerate(baseline):
        r = analyse_text(text, roots, words)
        if r:
            r['file'] = f'baseline-{i}'
            tmp.append(r)
    known = [r['known_pct'] for r in tmp]
    prod = [r['productive_pct'] for r in tmp]
    cls_total = Counter()
    for r in tmp:
        cls_total.update(r['unknown_classes'])
    out['corpus_baseline'] = {
        'snippets': len(tmp),
        'tokens': sum(r['tokens'] for r in tmp),
        'known_pct_mean': statistics.mean(known),
        'known_pct_median': statistics.median(known),
        'known_pct_min': min(known),
        'productive_pct_mean': statistics.mean(prod),
        'unknown_classes_total': dict(cls_total),
        'per_file': tmp,
    }

    # Register-matched baseline: modern Wikipedia text (wp-* sample copied
    # from esp_glm, the only surviving copy of the 20261001 extraction).
    wp_files = sorted(glob.glob(os.path.join(ROOT, 'GEN',
                                             'baseline_wp_sample', '*.txt')))
    if wp_files:
        tmp2 = []
        for i, f in enumerate(wp_files):
            text = open(f, encoding='utf-8', errors='replace').read()
            r = analyse_text(text, roots, words)
            if r:
                r['file'] = os.path.basename(f)
                tmp2.append(r)
        known = [r['known_pct'] for r in tmp2]
        prod = [r['productive_pct'] for r in tmp2]
        cls_total = Counter()
        for r in tmp2:
            cls_total.update(r['unknown_classes'])
        out['wp_baseline'] = {
            'snippets': len(tmp2),
            'tokens': sum(r['tokens'] for r in tmp2),
            'known_pct_mean': statistics.mean(known),
            'known_pct_median': statistics.median(known),
            'known_pct_min': min(known),
            'productive_pct_mean': statistics.mean(prod),
            'unknown_classes_total': dict(cls_total),
            'per_file': tmp2,
        }

    dest = os.path.join(ROOT, 'GEN', 'analysis.json')
    with open(dest, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)

    print(f"{'arm':<16}{'n':>4}{'tokens':>9}{'known%':>9}{'med':>7}"
          f"{'min':>7}{'prod%':>7}  top-unknown")
    for name, a in out.items():
        n = a.get('files', a.get('snippets', 0))
        tops = sorted(a['unknown_classes_total'].items(),
                      key=lambda kv: -kv[1])[:3]
        tstr = ', '.join(f"{k}:{v}" for k, v in tops)
        print(f"{name:<16}{n:>4}{a['tokens']:>9}"
              f"{a['known_pct_mean']:>8.1f}{a['known_pct_median']:>7.1f}"
              f"{a['known_pct_min']:>7.1f}{a['productive_pct_mean']:>7.2f}"
              f"  {tstr}")
    print('wrote', dest)


if __name__ == '__main__':
    main()
