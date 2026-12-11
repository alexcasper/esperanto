#!/usr/bin/env python3
"""Paper-3 (CL2027) generation round: fresh Esperanto text from 3 model arms.

Calls each arm through the `hermes` CLI (provider auth handled by the lane
config), saves one file per generation plus a JSONL manifest with provenance
(arm, provider, model, prompt id, utc timestamp, sha256 of output).

Arms (ops_esp lane config):
  glm     -> zai / glm-5.3-flash
  gemini  -> antigravity / gemini-3.7-flash
  claude  -> copilot / claude-haiku-5.5

Determinism note: the CLI does not expose temperature/seed; the round is
provenance-reproducible (same prompts/models/date) but not token-identical.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'GEN')
HERMES_HOME = os.environ.get('HERMES_HOME', os.path.expanduser('~/.hermes/profiles/ops_esp'))

ARMS = {
    'glm': ('zai', 'glm-5.3-flash'),
    'gemini': ('antigravity', 'gemini-3.7-flash'),
    'claude': ('copilot', 'claude-haiku-5.5'),
}

# Fixed prompt set. ENU instructions demanding Esperanto output; p4 explicitly
# probes productive morphology (the paper's error surface).
PROMPTS = {
    'p1': 'Write a 150-word narrative paragraph in Esperanto about a traveller who misses the last train and must spend the night in a small seaside town. Output ONLY Esperanto text, no title, no commentary.',
    'p2': 'Write a 150-word expository paragraph in Esperanto explaining how bread is made, from grain to loaf. Output ONLY Esperanto text.',
    'p3': 'Write a short dialogue in Esperanto (6-8 turns) between two colleagues coordinating to finish a report before a deadline. Output ONLY Esperanto text.',
    'p4': 'Write a 120-word text in Esperanto describing a busy market square. You MUST use at least one derivative with each of these suffixes/prefixes: -ejo, -isto, -ulo, -aĵo, mal-, -igi. Output ONLY Esperanto text.',
    'p5': 'A little robot walks through a forest and meets an old woodcutter. Continue this story for 150 words in Esperanto. Output ONLY Esperanto text.',
    'p6': 'Write a 150-word letter in Esperanto to a city council suggesting that the old library be turned into a community centre. Output ONLY Esperanto text.',
    'p7': 'Summarise in Esperanto (about 120 words) why public transport in large cities is often crowded, and propose two solutions. Output ONLY Esperanto text.',
    'p8': 'Write a 120-word weather report in Esperanto for tomorrow in a coastal region, mentioning wind, rain and temperatures. Output ONLY Esperanto text.',
    'p9': 'Explain in Esperanto (about 120 words) how a seed becomes a tree, using passive constructions at least twice. Output ONLY Esperanto text.',
    'p10': 'Write a short fairy tale opening in Esperanto (about 120 words) about a fisherman who catches a talking fish. Output ONLY Esperanto text.',
    'p11': 'Describe in Esperanto (about 120 words) the differences between living in a village and living in a city, giving your opinion. Output ONLY Esperanto text.',
    'p12': 'Write a 120-word news bulletin in Esperanto about a fictional small town opening a new bicycle path. Output ONLY Esperanto text.',
}

PIPE_JUNK = re.compile(r'__HERMES_[A-Z0-9_]+__[^\n]*(?:\n|$)')


def clean(text):
    """Strip hermes CLI pipe/cwd trailer junk."""
    return PIPE_JUNK.sub('', text).strip()


def call(arm, prompt):
    provider, model = ARMS[arm]
    cmd = ['hermes', '-z', prompt, '--provider', provider, '--model', model,
           '--cli', '--in', ROOT]
    env = dict(os.environ, HERMES_HOME=HERMES_HOME)
    r = subprocess.run(cmd, capture_output=True, text=True, env=env,
                       timeout=600)
    return clean(r.stdout or '')


def main():
    os.makedirs(OUT, exist_ok=True)
    manifest_path = os.path.join(OUT, 'manifest.jsonl')
    todo = [(arm, pid) for arm in ARMS for pid in PROMPTS]
    done = set()
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding='utf-8') as fh:
            for line in fh:
                try:
                    m = json.loads(line)
                    done.add((m['arm'], m['prompt_id']))
                except Exception:
                    pass
    fh = open(manifest_path, 'a', encoding='utf-8')
    for arm, pid in todo:
        if (arm, pid) in done:
            continue
        arm_dir = os.path.join(OUT, arm)
        os.makedirs(arm_dir, exist_ok=True)
        out_path = os.path.join(arm_dir, f'{pid}.txt')
        if os.path.exists(out_path):
            continue
        t0 = datetime.now(timezone.utc)
        try:
            text = call(arm, PROMPTS[pid])
        except subprocess.TimeoutExpired:
            text = ''
            status = 'timeout'
        else:
            status = 'ok' if text else 'empty'
        with open(out_path, 'w', encoding='utf-8') as o:
            o.write(text)
        rec = {
            'arm': arm,
            'provider': ARMS[arm][0],
            'model': ARMS[arm][1],
            'prompt_id': pid,
            'prompt': PROMPTS[pid],
            'file': os.path.relpath(out_path, ROOT),
            'sha256_12': hashlib.sha256(text.encode()).hexdigest()[:12],
            'chars': len(text),
            'status': status,
            'utc_start': t0.isoformat(),
            'utc_end': datetime.now(timezone.utc).isoformat(),
        }
        fh.write(json.dumps(rec, ensure_ascii=False) + '\n')
        fh.flush()
        print(f"{arm}/{pid}: {status} {len(text)} chars", flush=True)
    fh.close()
    print('DONE', flush=True)


if __name__ == '__main__':
    sys.exit(main())
