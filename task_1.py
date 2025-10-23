import time
import random
from lru_cache import LRUCache


def range_sum_no_cache(array, left, right):
    return sum(array[left : right + 1])


def update_no_cache(array, index, value):
    array[index] = value


def range_sum_with_cache(array, left, right, cache):
    key = (left, right)
    cached = cache.get(key)
    if cached != -1:
        return cached
    value = sum(array[left : right + 1])
    cache.put(key, value)
    return value


def update_with_cache(array, index, value, cache):
    array[index] = value
    keys = list(cache.cache.keys())
    for left, right in keys:
        if left <= index <= right:
            node = cache.cache.pop((left, right))
            cache.list.remove(node)


def run_without_cache(array, queries):
    checksum = 0
    for item in queries:
        if item[0] == "Range":
            _, left, right = item
            checksum ^= range_sum_no_cache(array, left, right)
        else:
            _, index, value = item
            update_no_cache(array, index, value)
    return checksum


def run_with_cache(array, queries, capacity=1000):
    cache = LRUCache(capacity)
    checksum = 0
    for item in queries:
        if item[0] == "Range":
            _, left, right = item
            checksum ^= range_sum_with_cache(array, left, right, cache)
        else:
            _, index, value = item
            update_with_cache(array, index, value, cache)
    return checksum


def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [
        (random.randint(0, n // 2), random.randint(n // 2, n - 1))
        for _ in range(hot_pool)
    ]
    queries = []
    for _ in range(q):
        if random.random() < p_update:  # ~3% запитів — Update
            idx = random.randint(0, n - 1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:  # ~97% — Range
            if random.random() < p_hot:  # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:  # 5% — випадкові діапазони
                left = random.randint(0, n - 1)
                right = random.randint(left, n - 1)
            queries.append(("Range", left, right))
    return queries


def main():
    random.seed(42)
    n = 100_000
    q = 50_000

    array = [random.randint(1, 100) for _ in range(n)]
    queries = make_queries(n, q)

    array_no_cache = array.copy()
    t0 = time.perf_counter()
    run_without_cache(array_no_cache, queries)
    t1 = time.perf_counter()
    no_cache_time = t1 - t0

    array_with_cache = array.copy()
    t2 = time.perf_counter()
    run_with_cache(array_with_cache, queries, capacity=1000)
    t3 = time.perf_counter()
    with_cache_time = t3 - t2

    speedup = no_cache_time / with_cache_time if with_cache_time > 0 else float("inf")

    print(f"No cache : {no_cache_time:7.2f} s")
    print(f"LRU cache: {with_cache_time:7.2f} s  (speedup ×{speedup:.2f})")


if __name__ == "__main__":
    main()
