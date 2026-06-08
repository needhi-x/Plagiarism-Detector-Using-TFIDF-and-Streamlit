import re

def clean_text(text):
    text = text.lower()

    # remove weird symbols but keep structure
    text = re.sub(r"[^a-z0-9\s\.]", " ", text)

    # normalize spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def split_sentences(text):
    # REAL sentence splitting (FIX for your bug)
    sentences = re.split(r"[\.!\n]+", text)

    cleaned = []
    for s in sentences:
        s = s.strip()
        if len(s.split()) > 4:   # IMPORTANT: prevents 1-line collapse
            cleaned.append(s)

    return cleaned