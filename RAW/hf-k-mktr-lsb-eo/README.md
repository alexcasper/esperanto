<!-- PROVENANCE (ops_esp, 2026-11-17, bead esp-7pg): fetched from
https://huggingface.co/datasets/k-mktr/esperanto_lsb_eo. Local file:
data/data.parquet (blob gitignored), 2,259,684 B, sha256-12 dad9d0223f90.
Verified on load: 31,077 verse rows, same verse-level schema. Dedupe note:
partial overlap with RAW/wsrc Zamenhof Psalmaro excerpts. Licence per card:
public domain (1926 edition, copyright expired). Upstream README follows. -->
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
    num_examples: 31077
  num_rows: 31077
configs:
- config_name: default
  data_files: data/data.parquet
---

# Esperanto Bible (La Sankta Biblio)

## Description

La Sankta Biblio (The Holy Bible) is a complete translation of the Bible into Esperanto, the international auxiliary language. Published in 1926, this translation was prepared by a team of Esperanto-speaking scholars from the original Hebrew and Greek texts. It is distinct from the Londona Biblio already in the collection, representing a different translation tradition within the Esperanto-speaking community. It includes the Protestant canon (66 books).

## Dataset Structure

Each row represents one Bible verse.

| Column | Type | Description |
|--------|------|-------------|
| `translation_id` | string | Translation identifier |
| `translation` | string | Full translation name |
| `language` | string | Language code |
| `book_number` | int32 | Book number (1-65) |
| `book` | string | Book name |
| `book_abbr` | string | Book abbreviation |
| `chapter` | int32 | Chapter number |
| `verse` | string | Verse number (may include suffixes like `13a`) |
| `verse_number` | int32 | Numeric part of verse |
| `verse_suffix` | string | Verse suffix (e.g. `a`, `b`) or null |
| `verse_id` | string | Unique verse identifier (`{book_abbr}_{chapter}_{verse}`) |
| `text` | string | Verse text |

## Statistics

- **Books:** 65
- **Verses:** 31,077
- **Language:** Esperanto
- **Format:** Parquet (ZSTD compressed)
- **File size:** 2.16 MB

## Usage

```python
from datasets import load_dataset

dataset = load_dataset("k-mktr/esperanto_lsb_eo", split="train")
print(dataset[0])
# {'translation_id': 'esperanto_lsb_eo', 'book': '...', 'chapter': 1, 'verse': '1', 'text': '...'}
```

## License

Public domain (1926 edition, copyright expired).
