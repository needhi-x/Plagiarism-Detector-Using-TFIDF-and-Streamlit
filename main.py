from core.utils import preprocess_text, read_file
from core.naive import naive_match
from core.kmp import kmp_search
from core.rabin_karp import rabin_karp_search

def calculate_similarity(matches, total):
    return (matches / total) * 100 if total > 0 else 0

def main():
    original = read_file("documents/original.txt")
    submitted = read_file("documents/submitted.txt")

    original_clean = preprocess_text(original)
    submitted_clean = preprocess_text(submitted)

    sentences = submitted_clean.split(".")

    match_count = 0
    matched_sentences = []

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue

        if (kmp_search(original_clean, sentence) or
            rabin_karp_search(original_clean, sentence) or
            naive_match(original_clean, sentence)):

            match_count += 1
            matched_sentences.append(sentence)

    similarity = calculate_similarity(match_count, len(sentences))

    print("\n===== PLAGIARISM REPORT =====")
    print(f"Total Sentences: {len(sentences)}")
    print(f"Matched Sentences: {match_count}")
    print(f"Plagiarism Score: {similarity:.2f}%")

    print("\nMatched Content:")
    for m in matched_sentences:
        print(" -", m)

    with open("outputs/report.txt", "w") as f:
        f.write(f"Plagiarism Score: {similarity}%\n")
        f.write("\nMatched Sentences:\n")
        for m in matched_sentences:
            f.write(m + "\n")

if __name__ == "__main__":
    main()