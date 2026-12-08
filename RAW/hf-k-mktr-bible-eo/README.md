<!-- PROVENANCE (ops_esp, 2026-11-17, bead esp-7pg): fetched from
https://huggingface.co/datasets/k-mktr/esperanto_bible_eo. Local file:
data/data.parquet (blob gitignored), 2,261,142 B, sha256-12 f4b9a8eb3478.
Verified on load: 31,102 verse rows, full Protestant canon, verse-level
schema. Dedupe note: partial overlap with RAW/wsrc Zamenhof Psalmaro
excerpts — dedupe verses at corpus-ingest time. Licence per card: public
domain (copyright expired). Upstream README follows. -->
---
dataset_info:
- config_name: default
  features:
  - name: translation_id
    dtype: string
  - name: translation
    dtype: string
  - name: language
    dtype: string
  - name: book_number
    dtype: int32
  - name: book
    dtype: string
  - name: book_abbr
    dtype: string
  - name: chapter
    dtype: int32
  - name: verse
    dtype: string
  - name: verse_number
    dtype: int32
  - name: verse_suffix
    dtype: string
  - name: verse_id
    dtype: string
  - name: text
    dtype: string
  splits:
  - name: train
    num_examples: 31102
  num_rows: 31102
configs:
- config_name: default
  data_files: data/data.parquet
---

# Esperanto Bible (Londona Biblio)

## Description

The Londona Biblio (London Bible) is a complete translation of the Bible into Esperanto, the international auxiliary language created by L. L. Zamenhof. The translation was prepared by a team of Esperanto-speaking scholars and published by the British and Foreign Bible Society. It includes the Protestant canon (66 books). This translation is significant as it makes the Bible accessible to Esperanto speakers worldwide and represents one of the major literary works in the Esperanto language.

## Dataset Structure

Each row represents one Bible verse.

| Column | Type | Description |
|--------|------|-------------|
| `translation_id` | string | Translation identifier |
| `translation` | string | Full translation name |
| `language` | string | Language code |
| `book_number` | int32 | Book number (1-66) |
| `book` | string | Book name |
| `book_abbr` | string | Book abbreviation |
| `chapter` | int32 | Chapter number |
| `verse` | string | Verse number (may include suffixes like `13a`) |
| `verse_number` | int32 | Numeric part of verse |
| `verse_suffix` | string | Verse suffix (e.g. `a`, `b`) or null |
| `verse_id` | string | Unique verse identifier (`{book_abbr}_{chapter}_{verse}`) |
| `text` | string | Verse text |

## Statistics

- **Books:** 66
- **Verses:** 31102
- **Language:** Esperanto
- **Format:** Parquet (ZSTD compressed)
- **File size:** 2.16 MB

## Usage

```python
from datasets import load_dataset

dataset = load_dataset("k-mktr/esperanto_bible_eo", split="train")
print(dataset[0])
# {'translation_id': 'esperanto_bible_eo', 'book': '...', 'chapter': 1, 'verse': '1', 'text': '...'}
```

## License

Public domain (copyright expired).
