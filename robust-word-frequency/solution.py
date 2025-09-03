import re
from collections import Counter

STOPWORDS = {
    'a','an','the','of','in','on','for','to','and','or','is','are','be','been','am'
}

# Replace non-word (unicode aware) with spaces; keep letters, digits, underscore
CLEAN_PATTERN = re.compile(r'[^\w\s]', flags=re.UNICODE)

def normalize(text: str) -> list[str]:
    if not text:
        return []
    s = text.lower()
    s = CLEAN_PATTERN.sub(' ', s)
    words = [w for w in s.split() if w and w not in STOPWORDS]
    return words

def top_n_words(text: str, n: int) -> list[tuple[str, int]]:
    if not text or n <= 0:
        return []
    words = normalize(text)
    if not words:
        return []
    ctr = Counter(words)
    items = sorted(ctr.items(), key=lambda x: (-x[1], x[0]))
    return items[:n]

if __name__ == "__main__":
    demo = "The the, apple! Apple; of... banana? banana BANANA."
    print(top_n_words(demo, 3))