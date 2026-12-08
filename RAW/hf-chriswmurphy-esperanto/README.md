<!-- PROVENANCE (ops_esp, 2026-11-17, bead esp-u3i): fetched from
https://huggingface.co/datasets/chriswmurphy/esperanto. Local files (blobs
gitignored): data/train-00000-of-00002-fc53aaae698a3e99.parquet
184,470,909 B sha256-12 9dd7f7ade974;
data/train-00001-of-00002-0623de87208d50e7.parquet 288,565,969 B
(4,574,372 rows total, single 'text' column). LICENCE: none declared
upstream — ingestion APPROVED BY OWNER (alex, 2026-11-17 chat: "assume u3i
is ok to work with"); recorded as owner-approved unknown licence, caveat
attached to any downstream publication. Light checks recorded on esp-u3i:
scorer known% mean 88.3 / median 91.1 over 300-row sample (healthy mixed
community text band); sentence-level rows (~102-char median); sources appear
mixed (Tatoeba-style, Wikipedia, news, OCR'd literature with rare
pre-Unicode ligature artifacts ~0.04%). Overlaps likely with existing
Tatoeba/Wikipedia holdings — dedupe at any corpus-ingest time; NOT promoted
into CORPUS in this pass. Upstream README follows. -->
---
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*
dataset_info:
  features:
  - name: text
    dtype: string
  splits:
  - name: train
    num_bytes: 722828315
    num_examples: 4574372
  download_size: 473036878
  dataset_size: 722828315
---
# Dataset Card for "esperanto"

[More Information needed](https://github.com/huggingface/datasets/blob/main/CONTRIBUTING.md#how-to-contribute-to-the-dataset-cards)