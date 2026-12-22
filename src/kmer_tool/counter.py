from collections import Counter
from concurrent.futures import ProcessPoolExecutor

def _count(chunk: str, k: int) -> Counter:
    return Counter(chunk[i:i+k] for i in range(len(chunk) - k + 1))

def count_kmers(text: str, k: int, kmers: dict) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """
        
    workers = 4
    n = len(text) - k + 1
    if n <= 0:
        return {}
    
    size = -(-n//workers)
    chunks = [text[s:s+size+k-1] for s in range(0, n, size)]

    total = Counter()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for part in pool.map(_count, chunks, [k] * len(chunks)):
            total.update(part)
    return dict(total)


    # # check for off by one error
    kmers = {}

    # for i in range(len(text) - k + 1): 
    #     kmer = text[i:i+k]
    #     kmers[kmer] = kmers.get(kmer, 0) + 1

    # return kmers




    # TODO: Implement your counting algorithm here. You may add modules in src/.
    raise NotImplementedError("Implement count_kmers")
