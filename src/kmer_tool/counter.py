def count_kmers(text: str, k: int) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """

    kmers = {}

    if len(text) < k:
        return kmers

    # check for off by one error
    for i in range(len(text) - k + 1): 
        kmer = text[i:i+k]

        if kmer not in kmers:
            kmers[kmer] = 1
        else:
            kmers[kmer] += 1

    return kmers


    # TODO: Implement your counting algorithm here. You may add modules in src/.
    raise NotImplementedError("Implement count_kmers")
