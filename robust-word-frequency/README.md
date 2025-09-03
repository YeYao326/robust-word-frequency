# Robust Word Frequency

A Python implementation for extracting the top-N most frequent words from text.
Designed with production-style practices: normalization, stopword removal, Unicode handling, deterministic ordering, and unit tests.

## Features
- Normalize text (lowercasing, punctuation stripping, whitespace cleanup)
- Exclude common English stopwords
- Handle Unicode characters correctly
- Deterministic tie-breaking (alphabetical order)
- Scales to large inputs (tested on 100k+ tokens)

## Example
```python
from solution import top_n_words

text = "The the, apple! Apple; of... banana?"
print(top_n_words(text, 2))
# [('apple', 2), ('banana', 1)]
```

## Tests
Unit tests are included with `pytest`:
```bash
pip install -r requirements.txt
pytest -q
```