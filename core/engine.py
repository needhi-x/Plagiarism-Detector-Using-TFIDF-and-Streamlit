from core.kmp import kmp_search
from core.rabin_karp import rabin_karp_search

class PlagiarismEngine:

    def __init__(self, method="hybrid"):
        self.method = method

    def match(self, text, pattern):

        if self.method == "kmp":
            return kmp_search(text, pattern)

        elif self.method == "rabin":
            return rabin_karp_search(text, pattern)

        else:  # HYBRID (INDUSTRY STANDARD)
            return (
                kmp_search(text, pattern)
                or rabin_karp_search(text, pattern)
                or pattern in text
            )

    def similarity_score(self, matches, total):
        if total == 0:
            return 0.0
        return round((matches / total) * 100, 2)