def build_prefix(pattern):
    n = len(pattern)
    prefix = [0] * n
    k = 0
    for i in range(1, n):
        while k > 0 and pattern[k] != pattern[i]:
            k = prefix[k - 1]
        if pattern[k] == pattern[i]:
            k += 1
        prefix[i] = k
    return prefix

def kmp(text, pattern):
    prefix = build_prefix(pattern)
    result = []
    k = 0

    for i in range(len(text)):
        while k > 0 and pattern[k] != text[i]:
            k = prefix[k - 1]
        if pattern[k] == text[i]:
            k += 1
        if k == len(pattern):
            result.append(i - k + 1)
            k = prefix[k - 1]

    return result
    #O(N + M)
    #O(M)
