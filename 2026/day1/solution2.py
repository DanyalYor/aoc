from collections import Counter

with open("input") as input:
    ids = [s.strip() for s in input.read().split("\n") if s.strip()]
    integer_ids = list(map(int, ids))
    freq_counter = Counter(integer_ids)
    sorted_ids = sorted(integer_ids, key=freq_counter.__getitem__, reverse=True)
    unique_sorted_ids = list(dict.fromkeys(sorted_ids))
    first, second, third = unique_sorted_ids[-3:]
    print(first * second * third)
