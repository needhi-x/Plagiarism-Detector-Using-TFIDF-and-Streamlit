def rabin_karp_search(text, pattern):
    d = 256
    q = 101

    m = len(pattern)
    n = len(text)

    if m > n:
        return False

    h = pow(d, m-1) % q
    p = 0
    t = 0

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i+m] == pattern:
                return True

        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i+m])) % q

    return False