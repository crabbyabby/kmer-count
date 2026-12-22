import os
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

def _count(chunk: str, k: int) -> Counter:
    kmers = {}
    for i in range(len(chunk) - k + 1):
        kmer = chunk[i:i+k]
        kmers[kmer] = kmers.get(kmer, 0) + 1
    return kmers

def count_kmers(text: str, k: int, kmers: dict) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """

    n = len(text) - k + 1
    if n <= 0:
        return {}
    
    workers = min(4, os.cpu_count() or 1)
    if n < 500_000 or workers == 1:   # starting guess; tune by timing
        return _count(text, k)
    
    step = -(-n // workers)
    chunks = [text[s:s+step+k-1] for s in range(0, n, step)]

    with ProcessPoolExecutor(max_workers=workers) as pool:
        parts = pool.map(_count, chunks, [k] * len(chunks))
        total = next(parts)
        for part in parts:
            for kmer, c in part.items():
                total[kmer] = total.get(kmer, 0) + c
    return total


    # # check for off by one error
    kmers = {}

    # for i in range(len(text) - k + 1): 
    #     kmer = text[i:i+k]
    #     kmers[kmer] = kmers.get(kmer, 0) + 1

    # return kmers




    # TODO: Implement your counting algorithm here. You may add modules in src/.
    raise NotImplementedError("Implement count_kmers")
