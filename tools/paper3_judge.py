#!/usr/bin/env python3
"""Paper-3 round 2: LLM-judge annotation of GEN/ texts for affix misuse.

Judge = zai / glm-5.3 (non-flash; different family from the flash arm it
mostly judges; declared in the manifest). Cross-arm texts are all judged by
the same model so scores are comparable; a second judge pass can be added
later by editing JUDGE.

For each GEN/<arm>/<pid>.txt the judge returns JSON:
  {"errors": [{"token": str, "quote": str, "type": str, "why": str}],
   "note": str}
Error types: affix_misuse | grammar | word_choice | other.

Writes GEN/judgments/<arm>_<pid>.json + GEN/judgments/manifest.jsonl.
Resumable.
"""
import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GEN = os.path.join(ROOT, 'GEN')
OUTD = os.path.join(GEN, 'judgments')
HERMES_HOME = os.environ.get('HERMES_HOME',
                             os.path.expanduser('~/.hermes/profiles/ops_esp'))
# Judge is configurable: PAPER3_JUDGE="provider:model:outdir" (default zai
# glm-5.3 -> judgments/). Round-3 cross-judge example:
#   PAPER3_JUDGE="antigravity:gemini-3.7-flash:judgments2"
_j = os.environ.get('PAPER3_JUDGE', 'zai:glm-5.3:judgments').split(':')
JUDGE = (_j[0], _j[1])
OUTD = os.path.join(GEN, _j[2] if len(_j) > 2 else 'judgments')

RUBRIC = (
    "You are a strict Esperanto proofreader judging MACHINE-GENERATED "
    "Esperanto text. Read the text and list every error, with special "
    "attention to AFFIX MISUSE: a productive suffix/prefix (-igi, -iĝi, "
    "-ejo, -isto, -ulo, -aĵo, mal-, re-, ek-, -em-, -ebl- ...) used where "
    "the plain root (or a different affix) is required, changing the "
    "meaning or producing a non-word. Also flag grammar errors, wrong "
    "word choices, untranslated English fragments, and invented roots "
    "that are not plausible Esperanto. Do NOT flag stylistic preferences, "
    "and do NOT flag words merely because they are not in a dictionary "
    "(regular compounds like 'biciklovojo' are fine if semantically "
    "transparent). Respond with ONLY a JSON object, no markdown:\n"
    '{"errors": [{"token": "<word/phrase>", "quote": "<short quote>", '
    '"type": "affix_misuse|grammar|word_choice|foreign|other", '
    '"why": "<one line>"}], "note": "<optional one-line overall note>"}\n'
    'If the text has no errors, output {"errors": [], "note": "clean"}.'
)

PIPE_JUNK = re.compile(r'__HERMES_[A-Z0-9_]+__[^\n]*(?:\n|$)')
JSON_RE = re.compile(r'\{.*\}', re.S)


def clean(text):
    return PIPE_JUNK.sub('', text).strip()


def judge(text):
    prompt = (RUBRIC + "\n\nTEXT:\n" + text[:4000])
    cmd = ['hermes', '-z', prompt, '--provider', JUDGE[0],
           '--model', JUDGE[1], '--cli', '--in', ROOT]
    env = dict(os.environ, HERMES_HOME=HERMES_HOME)
    r = subprocess.run(cmd, capture_output=True, text=True, env=env,
                       timeout=600)
    raw = clean(r.stdout or '')
    m = JSON_RE.search(raw)
    if not m:
        return {'raw': raw[:500], 'parse_error': True}
    try:
        obj = json.loads(m.group(0))
    except Exception:
        return {'raw': raw[:500], 'parse_error': True}
    obj.setdefault('errors', [])
    return obj


def main():
    os.makedirs(OUTD, exist_ok=True)
    manifest = os.path.join(OUTD, 'manifest.jsonl')
    done = set()
    if os.path.exists(manifest):
        with open(manifest, encoding='utf-8') as fh:
            for line in fh:
                try:
                    done.add(json.loads(line)['file_id'])
                except Exception:
                    pass
    fh = open(manifest, 'a', encoding='utf-8')
    for arm in sorted(os.listdir(GEN)):
        d = os.path.join(GEN, arm)
        if arm in ('judgments', 'baseline_wp_sample', 'analysis.json',
                   'manifest.jsonl') or not os.path.isdir(d):
            continue
        for path in sorted(os.listdir(d)):
            if not path.endswith('.txt'):
                continue
            file_id = f'{arm}_{path[:-4]}'
            if file_id in done:
                continue
            text = open(os.path.join(d, path), encoding='utf-8').read()
            t0 = datetime.now(timezone.utc)
            result = judge(text)
            outp = os.path.join(OUTD, file_id + '.json')
            with open(outp, 'w', encoding='utf-8') as o:
                json.dump({'file_id': file_id, 'arm': arm,
                           'judge_provider': JUDGE[0], 'judge_model': JUDGE[1],
                           'result': result}, o, ensure_ascii=False, indent=1)
            n_err = (-1 if result.get('parse_error')
                     else len(result.get('errors', []))) if isinstance(result, dict) else -1
            rec = {'file_id': file_id, 'arm': arm,
                   'judge': f'{JUDGE[0]}/{JUDGE[1]}',
                   'n_errors': n_err,
                   'parse_error': result.get('parse_error', False),
                   'sha256_12': hashlib.sha256(
                       text.encode()).hexdigest()[:12],
                   'utc': t0.isoformat()}
            fh.write(json.dumps(rec, ensure_ascii=False) + '\n')
            fh.flush()
            print(f"{file_id}: {n_err} errors", flush=True)
    fh.close()
    print('DONE', flush=True)


if __name__ == '__main__':
    main()
