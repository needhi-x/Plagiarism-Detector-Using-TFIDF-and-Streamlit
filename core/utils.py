import re

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9. ]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text