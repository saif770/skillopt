import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ══════════════════════════════════════════════════════════════════════
    #  EASY (perf_001 – perf_012)
    # ══════════════════════════════════════════════════════════════════════

    # ── perf_001 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_001",
        category="performance",
        difficulty="easy",
        description="""The following function checks if two lists have any common elements. It uses nested loops resulting in O(n*m) time:

```python
def have_common_elements(list_a, list_b):
    for a in list_a:
        for b in list_b:
            if a == b:
                return True
    return False
```

Optimize to O(n+m) using a set.""",
        starter_code="",
        test_code="""import time

assert have_common_elements([1, 2, 3], [4, 5, 6]) == False
assert have_common_elements([1, 2, 3], [3, 4, 5]) == True
assert have_common_elements([], [1, 2]) == False
assert have_common_elements([1], [1]) == True

# Performance check
big_a = list(range(10000))
big_b = list(range(10000, 20000))
assert have_common_elements(big_a, big_b) == False

start = time.time()
for _ in range(100):
    have_common_elements(big_a, big_b)
assert time.time() - start < 5.0, "Too slow for 100 iterations on 10k-element lists" """,
        solution="""def have_common_elements(list_a, list_b):
    set_b = set(list_b)
    for a in list_a:
        if a in set_b:
            return True
    return False""",
        hints=["Convert one list to a set for O(1) lookups"]
    ))

    # ── perf_002 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_002",
        category="performance",
        difficulty="easy",
        description="""This function builds a string by repeated concatenation. Each `+=` creates a new string object:

```python
def build_string(words):
    result = ""
    for w in words:
        result += w + " "
    return result.strip()
```

Optimize using `str.join`.""",
        starter_code="",
        test_code="""import time

assert build_string(["hello", "world"]) == "hello world"
assert build_string([]) == ""
assert build_string(["single"]) == "single"

words = ["word"] * 50000
expected = " ".join(words)
assert build_string(words) == expected

start = time.time()
build_string(words)
elapsed = time.time() - start
assert elapsed < 2.0, f"join should be fast, took {elapsed:.3f}s" """,
        solution="""def build_string(words):
    return " ".join(words)""",
        hints=["str.join() allocates memory once instead of creating intermediate strings"]
    ))

    # ── perf_003 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_003",
        category="performance",
        difficulty="easy",
        description="""This function counts duplicates in a list using O(n²) pairwise comparison:

```python
def count_duplicates(items):
    count = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                count += 1
                break
    return count
```

Optimize using a frequency counter.""",
        starter_code="",
        test_code="""import time

assert count_duplicates([1, 2, 3, 1, 2]) == 2
assert count_duplicates([1, 1, 1]) == 1
assert count_duplicates([1, 2, 3]) == 0
assert count_duplicates([]) == 0

items = list(range(5000)) * 3
start = time.time()
result = count_duplicates(items)
elapsed = time.time() - start
assert result == 5000
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import Counter

def count_duplicates(items):
    freq = Counter(items)
    return sum(1 for v in freq.values() if v > 1)""",
        hints=["Use collections.Counter to count occurrences in O(n)"]
    ))

    # ── perf_004 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_004",
        category="performance",
        difficulty="easy",
        description="""This function sums even numbers from a list by iterating twice — once with append, then summing:

```python
def sum_evens(nums):
    evens = []
    for n in nums:
        if n % 2 == 0:
            evens.append(n)
    total = 0
    for e in evens:
        total += e
    return total
```

Optimize by summing in a single pass with a generator expression.""",
        starter_code="",
        test_code="""import time

assert sum_evens([1, 2, 3, 4, 5, 6]) == 12
assert sum_evens([1, 3, 5]) == 0
assert sum_evens([]) == 0

nums = list(range(100000))
start = time.time()
result = sum_evens(nums)
elapsed = time.time() - start
assert result == sum(range(0, 100000, 2))
assert elapsed < 1.0, f"Took {elapsed:.3f}s" """,
        solution="""def sum_evens(nums):
    return sum(n for n in nums if n % 2 == 0)""",
        hints=["Combine filtering and summing into a single pass"]
    ))

    # ── perf_005 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_005",
        category="performance",
        difficulty="easy",
        description="""This function reverses a list by repeatedly popping from the end into a new list:

```python
def reverse_list(lst):
    reversed_lst = []
    while lst:
        reversed_lst.append(lst.pop())
    return reversed_lst
```

The `.pop()` modifies the original list and has overhead. Optimize with slicing or reversed().""",
        starter_code="",
        test_code="""import time

assert reverse_list([1, 2, 3]) == [3, 2, 1]
assert reverse_list([]) == []
assert reverse_list([1]) == [1]

big = list(range(100000))
start = time.time()
r = reverse_list(big)
elapsed = time.time() - start
assert r == list(range(99999, -1, -1))
assert elapsed < 1.0, f"Took {elapsed:.3f}s" """,
        solution="""def reverse_list(lst):
    return lst[::-1]""",
        hints=["Slicing creates a reversed copy without mutating the original"]
    ))

    # ── perf_006 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_006",
        category="performance",
        difficulty="easy",
        description="""This function checks if a number is prime by testing all divisors up to n:

```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
```

Optimize by only checking up to the square root of n.""",
        starter_code="",
        test_code="""import time, math

assert is_prime(2) == True
assert is_prime(17) == True
assert is_prime(1) == False
assert is_prime(4) == False
assert is_prime(9973) == True

start = time.time()
for n in range(2, 10000):
    is_prime(n)
elapsed = time.time() - start
assert elapsed < 2.0, f"Took {elapsed:.3f}s for 10k checks" """,
        solution="""def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True""",
        hints=["Only check divisors up to sqrt(n); skip multiples of 2 and 3"]
    ))

    # ── perf_007 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_007",
        category="performance",
        difficulty="easy",
        description="""This function finds duplicates in a list by checking every pair:

```python
def find_duplicates(lst):
    dupes = []
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j] and lst[i] not in dupes:
                dupes.append(lst[i])
    return sorted(dupes)
```

Optimize using a set to track seen items.""",
        starter_code="",
        test_code="""import time

assert find_duplicates([1, 2, 3, 1, 2]) == [1, 2]
assert find_duplicates([1, 2, 3]) == []
assert find_duplicates([1, 1, 1]) == [1]

big = list(range(10000)) * 2
start = time.time()
r = find_duplicates(big)
elapsed = time.time() - start
assert r == list(range(10000))
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def find_duplicates(lst):
    seen = set()
    dupes = set()
    for item in lst:
        if item in seen:
            dupes.add(item)
        seen.add(item)
    return sorted(dupes)""",
        hints=["Track seen items with a set; items in both seen and duplicates are answers"]
    ))

    # ── perf_008 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_008",
        category="performance",
        difficulty="easy",
        description="""This function flattens a list of lists using nested loops with append:

```python
def flatten(lists):
    result = []
    for sublist in lists:
        for item in sublist:
            result.append(item)
    return result
```

Optimize using a list comprehension or itertools.chain.""",
        starter_code="",
        test_code="""import time

assert flatten([[1, 2], [3], [4, 5, 6]]) == [1, 2, 3, 4, 5, 6]
assert flatten([]) == []
assert flatten([[], [1], []]) == [1]

big = [list(range(100)) for _ in range(10000)]
start = time.time()
r = flatten(big)
elapsed = time.time() - start
assert len(r) == 1000000
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def flatten(lists):
    return [item for sublist in lists for item in sublist]""",
        hints=["List comprehensions are faster than explicit loops with append"]
    ))

    # ── perf_009 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_009",
        category="performance",
        difficulty="easy",
        description="""This function computes factorial recursively with no memoization:

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

When called repeatedly for different values, it recomputes everything. Add memoization using functools.lru_cache.""",
        starter_code="",
        test_code="""import time

assert factorial(0) == 1
assert factorial(1) == 1
assert factorial(5) == 120
assert factorial(10) == 3628800

start = time.time()
for n in range(30):
    factorial(20)
elapsed = time.time() - start
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""from functools import lru_cache

@lru_cache(maxsize=None)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)""",
        hints=["functools.lru_cache caches return values to avoid recomputation"]
    ))

    # ── perf_010 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_010",
        category="performance",
        difficulty="easy",
        description="""This function counts word frequencies by checking membership in a list:

```python
def word_frequencies(text):
    words = text.split()
    result = {}
    for w in words:
        if w not in result:
            result[w] = 0
        result[w] += 1
    return result
```

Optimize by using collections.Counter or dict.get.""",
        starter_code="",
        test_code="""import time

assert word_frequencies("a b a c b a") == {"a": 3, "b": 2, "c": 1}
assert word_frequencies("") == {}
assert word_frequencies("hello") == {"hello": 1}

text = " ".join(["word"] * 50000 + ["other"] * 30000)
start = time.time()
r = word_frequencies(text)
elapsed = time.time() - start
assert r["word"] == 50000
assert r["other"] == 30000
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import Counter

def word_frequencies(text):
    return dict(Counter(text.split()))""",
        hints=["Counter is implemented in C and is much faster than manual counting"]
    ))

    # ── perf_011 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_011",
        category="performance",
        difficulty="easy",
        description="""This function finds the maximum value in a list without using built-in max, using nested comparisons:

```python
def find_max(lst):
    max_val = lst[0]
    for i in range(len(lst)):
        is_max = True
        for j in range(len(lst)):
            if lst[j] > lst[i]:
                is_max = False
                break
        if is_max:
            max_val = lst[i]
    return max_val
```

The inner loop is unnecessary. Optimize with a single pass.""",
        starter_code="",
        test_code="""import time

assert find_max([1, 2, 3, 4, 5]) == 5
assert find_max([5, 4, 3, 2, 1]) == 5
assert find_max([3]) == 3
assert find_max([-1, -5, -2]) == -1

big = list(range(100000))
start = time.time()
r = find_max(big)
elapsed = time.time() - start
assert r == 99999
assert elapsed < 1.0, f"Took {elapsed:.3f}s" """,
        solution="""def find_max(lst):
    max_val = lst[0]
    for val in lst[1:]:
        if val > max_val:
            max_val = val
    return max_val""",
        hints=["Track the maximum in a single pass through the list"]
    ))

    # ── perf_012 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_012",
        category="performance",
        difficulty="easy",
        description="""This function removes duplicates from a sorted list by creating a new list:

```python
def remove_duplicates(sorted_lst):
    result = []
    for item in sorted_lst:
        if item not in result:
            result.append(item)
    return result
```

The `item not in result` check is O(n). Optimize using a set or two-pointer technique.""",
        starter_code="",
        test_code="""import time

assert remove_duplicates([1, 1, 2, 2, 3]) == [1, 2, 3]
assert remove_duplicates([1, 2, 3]) == [1, 2, 3]
assert remove_duplicates([]) == []

big = sorted(list(range(5000)) * 3)
start = time.time()
r = remove_duplicates(big)
elapsed = time.time() - start
assert r == list(range(5000))
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def remove_duplicates(sorted_lst):
    if not sorted_lst:
        return []
    result = [sorted_lst[0]]
    for item in sorted_lst[1:]:
        if item != result[-1]:
            result.append(item)
    return result""",
        hints=["Since the list is sorted, just compare with the last added element"]
    ))

    # ══════════════════════════════════════════════════════════════════════
    #  MEDIUM (perf_013 – perf_042)
    # ══════════════════════════════════════════════════════════════════════

    # ── perf_013 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_013",
        category="performance",
        difficulty="medium",
        description="""This function computes the longest common subsequence using naive recursion, which has exponential time:

```python
def lcs(s1, s2):
    if not s1 or not s2:
        return 0
    if s1[0] == s2[0]:
        return 1 + lcs(s1[1:], s2[1:])
    return max(lcs(s1[1:], s2), lcs(s1, s2[1:]))
```

Optimize using dynamic programming.""",
        starter_code="",
        test_code="""import time

assert lcs("abcde", "ace") == 3
assert lcs("abc", "abc") == 3
assert lcs("abc", "def") == 0
assert lcs("", "abc") == 0

s1 = "a" * 500 + "b" * 500
s2 = "b" * 500 + "a" * 500
start = time.time()
r = lcs(s1, s2)
elapsed = time.time() - start
assert r == 500
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]""",
        hints=["Use a 2D DP table to avoid recomputing overlapping subproblems"]
    ))

    # ── perf_014 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_014",
        category="performance",
        difficulty="medium",
        description="""This function processes items from a file-like source in memory all at once:

```python
def process_large_source(lines):
    data = []
    for line in lines:
        data.append(line.strip().upper())
    total = 0
    for d in data:
        if d.startswith("A"):
            total += len(d)
    return total
```

If `lines` is an iterator over millions of items, this loads everything into memory. Optimize using a generator to process lazily.""",
        starter_code="",
        test_code="""import time

def fake_source(n):
    for i in range(n):
        yield f"item_{i % 100}_data"

start = time.time()
r = process_large_source(fake_source(200000))
elapsed = time.time() - start
assert isinstance(r, int)
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def process_large_source(lines):
    return sum(len(line.strip().upper()) for line in lines if line.strip().upper().startswith("A"))""",
        hints=["Use a generator expression to avoid building the intermediate list in memory"]
    ))

    # ── perf_015 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_015",
        category="performance",
        difficulty="medium",
        description="""This function computes powers of 2 up to n by repeated multiplication in a list:

```python
def powers_of_two(n):
    result = []
    val = 1
    for _ in range(n):
        result.append(val)
        val *= 2
    return result
```

Optimize using a list comprehension with bit shifting for speed.""",
        starter_code="",
        test_code="""import time

assert powers_of_two(0) == []
assert powers_of_two(1) == [1]
assert powers_of_two(5) == [1, 2, 4, 8, 16]
assert powers_of_two(10) == [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]

start = time.time()
r = powers_of_two(100000)
elapsed = time.time() - start
assert len(r) == 100000
assert r[-1] == 2 ** 99999
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def powers_of_two(n):
    return [1 << i for i in range(n)]""",
        hints=["Bit shifting is faster than multiplication for powers of 2"]
    ))

    # ── perf_016 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_016",
        category="performance",
        difficulty="medium",
        description="""This function deduplicates a list while preserving order using a list for tracking seen items:

```python
def ordered_unique(lst):
    seen = []
    result = []
    for item in lst:
        if item not in seen:
            seen.append(item)
            result.append(item)
    return result
```

The `item not in seen` check is O(n) for a list. Optimize using a set for O(1) lookups.""",
        starter_code="",
        test_code="""import time

assert ordered_unique([3, 1, 2, 1, 3]) == [3, 1, 2]
assert ordered_unique([]) == []
assert ordered_unique([1, 2, 3]) == [1, 2, 3]

big = list(range(10000)) * 3
start = time.time()
r = ordered_unique(big)
elapsed = time.time() - start
assert r == list(range(10000))
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def ordered_unique(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result""",
        hints=["Use a set for O(1) membership testing instead of a list"]
    ))

    # ── perf_017 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_017",
        category="performance",
        difficulty="medium",
        description="""This function computes the dot product of two vectors using a manual loop:

```python
def dot_product(a, b):
    result = 0
    for i in range(len(a)):
        result += a[i] * b[i]
    return result
```

Optimize using zip and sum with a generator expression.""",
        starter_code="",
        test_code="""import time

assert dot_product([1, 2, 3], [4, 5, 6]) == 32
assert dot_product([0], [0]) == 0
assert dot_product([1, -1], [1, -1]) == 2

a = list(range(100000))
b = list(range(100000))
start = time.time()
r = dot_product(a, b)
elapsed = time.time() - start
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def dot_product(a, b):
    return sum(x * y for x, y in zip(a, b))""",
        hints=["zip pairs elements efficiently; sum with a generator avoids intermediate list"]
    ))

    # ── perf_018 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_018",
        category="performance",
        difficulty="medium",
        description="""This function merges two sorted lists by concatenating and sorting:

```python
def merge_sorted(a, b):
    return sorted(a + b)
```

This is O(n log n). Optimize to O(n) using a merge algorithm.""",
        starter_code="",
        test_code="""import time

assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
assert merge_sorted([], [1, 2]) == [1, 2]
assert merge_sorted([], []) == []
assert merge_sorted([1, 2], []) == [1, 2]

a = list(range(0, 200000, 2))
b = list(range(1, 200000, 2))
start = time.time()
r = merge_sorted(a, b)
elapsed = time.time() - start
assert r == list(range(200000))
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def merge_sorted(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result""",
        hints=["Two-pointer merge runs in O(n) time and O(n) space"]
    ))

    # ── perf_019 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_019",
        category="performance",
        difficulty="medium",
        description="""This function groups items by key using a manual loop:

```python
def group_by_key(items, key_fn):
    groups = {}
    for item in items:
        k = key_fn(item)
        if k not in groups:
            groups[k] = []
        groups[k].append(item)
    return groups
```

Optimize using collections.defaultdict to avoid the key-existence check.""",
        starter_code="",
        test_code="""import time

result = group_by_key([1, 2, 3, 4, 5, 6], lambda x: x % 2)
assert result == {1: [1, 3, 5], 0: [2, 4, 6]}

result2 = group_by_key([], lambda x: x)
assert result2 == {}

items = list(range(100000))
start = time.time()
r = group_by_key(items, lambda x: x % 10)
elapsed = time.time() - start
assert len(r) == 10
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import defaultdict

def group_by_key(items, key_fn):
    groups = defaultdict(list)
    for item in items:
        groups[key_fn(item)].append(item)
    return dict(groups)""",
        hints=["defaultdict creates the default value automatically on first access"]
    ))

    # ── perf_020 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_020",
        category="performance",
        difficulty="medium",
        description="""This function computes the cumulative sum of a list:

```python
def cumulative_sum(lst):
    result = []
    for i in range(len(lst)):
        result.append(sum(lst[:i+1]))
    return result
```

Each `sum(lst[:i+1])` recomputes from scratch. Optimize by tracking a running total.""",
        starter_code="",
        test_code="""import time

assert cumulative_sum([1, 2, 3, 4]) == [1, 3, 6, 10]
assert cumulative_sum([]) == []
assert cumulative_sum([5]) == [5]

big = list(range(10000))
start = time.time()
r = cumulative_sum(big)
elapsed = time.time() - start
assert r[-1] == sum(big)
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def cumulative_sum(lst):
    result = []
    running = 0
    for val in lst:
        running += val
        result.append(running)
    return result""",
        hints=["Maintain a running total instead of recomputing the prefix sum each time"]
    ))

    # ── perf_021 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_021",
        category="performance",
        difficulty="medium",
        description="""This function searches for an item in a sorted list by scanning linearly:

```python
def sorted_search(sorted_lst, target):
    for i, val in enumerate(sorted_lst):
        if val == target:
            return i
        if val > target:
            return -1
    return -1
```

Optimize using binary search with bisect.""",
        starter_code="",
        test_code="""import time, bisect

lst = list(range(0, 1000000, 2))
assert sorted_search(lst, 500000) == 250000
assert sorted_search(lst, 1) == -1
assert sorted_search(lst, 0) == 0

start = time.time()
for target in range(0, 1000000, 100):
    sorted_search(lst, target)
elapsed = time.time() - start
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""import bisect

def sorted_search(sorted_lst, target):
    idx = bisect.bisect_left(sorted_lst, target)
    if idx < len(sorted_lst) and sorted_lst[idx] == target:
        return idx
    return -1""",
        hints=["bisect_left performs binary search in O(log n)"]
    ))

    # ── perf_022 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_022",
        category="performance",
        difficulty="medium",
        description="""This function computes moving averages of a window size k:

```python
def moving_average(lst, k):
    result = []
    for i in range(len(lst) - k + 1):
        window = lst[i:i+k]
        result.append(sum(window) / k)
    return result
```

Each window recomputes the sum from scratch. Optimize using a sliding window.""",
        starter_code="",
        test_code="""import time

assert moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
assert moving_average([1, 2], 1) == [1.0, 2.0]

big = list(range(100000))
start = time.time()
r = moving_average(big, 100)
elapsed = time.time() - start
assert len(r) == 99901
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def moving_average(lst, k):
    if k == 0:
        return []
    window_sum = sum(lst[:k])
    result = [window_sum / k]
    for i in range(k, len(lst)):
        window_sum += lst[i] - lst[i - k]
        result.append(window_sum / k)
    return result""",
        hints=["Maintain a running sum and subtract the element leaving the window"]
    ))

    # ── perf_023 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_023",
        category="performance",
        difficulty="medium",
        description="""This function converts a list of integers to a sorted set intersection:

```python
def intersect_sorted(a, b):
    return sorted(set(a) & set(b))
```

For very large lists, building sets then sorting is expensive. If both inputs are already sorted, optimize using a merge-like approach.""",
        starter_code="",
        test_code="""import time

assert intersect_sorted([1, 2, 3, 4], [2, 4, 6]) == [2, 4]
assert intersect_sorted([], [1, 2]) == []

a = sorted(range(0, 500000, 3))
b = sorted(range(0, 500000, 5))
start = time.time()
r = intersect_sorted(a, b)
elapsed = time.time() - start
assert r == sorted(set(a) & set(b))
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def intersect_sorted(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return result""",
        hints=["Two-pointer merge avoids building intermediate sets"]
    ))

    # ── perf_024 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_024",
        category="performance",
        difficulty="medium",
        description="""This function counts inversions in a list using O(n²) comparison:

```python
def count_inversions(lst):
    count = 0
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] > lst[j]:
                count += 1
    return count
```

Optimize using a modified merge sort that counts inversions during merge in O(n log n).""",
        starter_code="",
        test_code="""import time

assert count_inversions([2, 1, 3]) == 1
assert count_inversions([1, 2, 3]) == 0
assert count_inversions([3, 2, 1]) == 3
assert count_inversions([]) == 0

big = list(range(10000, 0, -1))
start = time.time()
r = count_inversions(big)
elapsed = time.time() - start
assert r == 49995000
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""def count_inversions(lst):
    if len(lst) <= 1:
        return 0
    mid = len(lst) // 2
    left = lst[:mid]
    right = lst[mid:]
    count = count_inversions(left) + count_inversions(right)
    i = j = k = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            lst[k] = left[i]
            i += 1
        else:
            lst[k] = right[j]
            count += len(left) - i
            j += 1
        k += 1
    while i < len(left):
        lst[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        lst[k] = right[j]
        j += 1
        k += 1
    return count""",
        hints=["Modify merge sort to count cross-inversions during the merge step"]
    ))

    # ── perf_025 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_025",
        category="performance",
        difficulty="medium",
        description="""This function computes the n-th Fibonacci number using naive recursion:

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```

This has exponential time complexity. Optimize with memoization or iteration.""",
        starter_code="",
        test_code="""import time

assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(10) == 55
assert fibonacci(20) == 6765

start = time.time()
r = fibonacci(500)
elapsed = time.time() - start
assert r == fibonacci(500)
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b""",
        hints=["Iterative approach computes in O(n) time and O(1) space"]
    ))

    # ── perf_026 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_026",
        category="performance",
        difficulty="medium",
        description="""This function transposes a matrix (list of lists) using nested loops:

```python
def transpose(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    result = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(matrix[i][j])
        result.append(new_row)
    return result
```

Optimize using zip for a more concise and faster solution.""",
        starter_code="",
        test_code="""import time

assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert transpose([[1]]) == [[1]]
assert transpose([]) == []

matrix = [list(range(1000)) for _ in range(1000)]
start = time.time()
r = transpose(matrix)
elapsed = time.time() - start
assert r[0][0] == 0
assert r[999][0] == 999
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def transpose(matrix):
    return [list(row) for row in zip(*matrix)]""",
        hints=["zip(*matrix) unpacks rows and groups by column index"]
    ))

    # ── perf_027 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_027",
        category="performance",
        difficulty="medium",
        description="""This function finds the k most common elements by counting and sorting:

```python
def top_k_frequent(lst, k):
    from collections import Counter
    counts = Counter(lst)
    sorted_items = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    return [item for item, count in sorted_items[:k]]
```

For large lists, sorting all counts is wasteful. Optimize using heapq.nlargest.""",
        starter_code="",
        test_code="""import time

assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
assert top_k_frequent([1], 1) == [1]

lst = list(range(10000)) * 100 + list(range(5000)) * 200
start = time.time()
r = top_k_frequent(lst, 10)
elapsed = time.time() - start
assert len(r) == 10
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import Counter
import heapq

def top_k_frequent(lst, k):
    counts = Counter(lst)
    return [item for item, _ in heapq.nlargest(k, counts.items(), key=lambda x: x[1])]""",
        hints=["heapq.nlargest is more efficient than full sort when k << n"]
    ))

    # ── perf_028 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_028",
        category="performance",
        difficulty="medium",
        description="""This function generates all permutations of a list using repeated slicing:

```python
def permutations(lst):
    if len(lst) <= 1:
        return [lst]
    result = []
    for i, item in enumerate(lst):
        rest = lst[:i] + lst[i+1:]
        for p in permutations(rest):
            result.append([item] + p)
    return result
```

For large lists, this creates many intermediate lists. Optimize by generating permutations in-place.""",
        starter_code="",
        test_code="""import time

r = permutations([1, 2, 3])
assert sorted(map(tuple, r)) == [(1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)]

r = permutations([])
assert r == [[]]

r = permutations([1])
assert r == [[1]]

start = time.time()
r = permutations([1, 2, 3, 4, 5, 6, 7, 8])
elapsed = time.time() - start
assert len(r) == 40320
assert elapsed < 10.0, f"Took {elapsed:.3f}s" """,
        solution="""def permutations(lst):
    result = []
    lst = list(lst)
    def _backtrack(start):
        if start == len(lst):
            result.append(lst[:])
            return
        for i in range(start, len(lst)):
            lst[start], lst[i] = lst[i], lst[start]
            _backtrack(start + 1)
            lst[start], lst[i] = lst[i], lst[start]
    _backtrack(0)
    return result""",
        hints=["In-place swapping avoids creating intermediate list copies at each level"]
    ))

    # ── perf_029 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_029",
        category="performance",
        difficulty="medium",
        description="""This function checks if a string is a palindrome by creating a reversed copy:

```python
def is_palindrome(s):
    return s == s[::-1]
```

While correct, s[::-1] creates a full copy. Optimize by comparing characters from both ends without extra allocation.""",
        starter_code="",
        test_code="""import time

assert is_palindrome("racecar") == True
assert is_palindrome("hello") == False
assert is_palindrome("a") == True
assert is_palindrome("") == True
assert is_palindrome("abba") == True

big_s = "a" * 500000 + "b" + "a" * 500000
start = time.time()
r = is_palindrome(big_s)
elapsed = time.time() - start
assert r == True
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def is_palindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return False
        i += 1
        j -= 1
    return True""",
        hints=["Two-pointer comparison avoids allocating a reversed copy"]
    ))

    # ── perf_030 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_030",
        category="performance",
        difficulty="medium",
        description="""This function removes all occurrences of a value from a list using a loop:

```python
def remove_all(lst, val):
    result = []
    for item in lst:
        if item != val:
            result.append(item)
    return result
```

Optimize using a list comprehension which is faster due to C-level iteration.""",
        starter_code="",
        test_code="""import time

assert remove_all([1, 2, 3, 2, 4], 2) == [1, 3, 4]
assert remove_all([], 1) == []
assert remove_all([1, 1, 1], 1) == []

big = [i % 100 for i in range(200000)]
start = time.time()
r = remove_all(big, 50)
elapsed = time.time() - start
assert all(x != 50 for x in r)
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def remove_all(lst, val):
    return [item for item in lst if item != val]""",
        hints=["List comprehensions are optimized at the C level in CPython"]
    ))

    # ── perf_031 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_031",
        category="performance",
        difficulty="medium",
        description="""This function computes the mode (most frequent value) using repeated count calls:

```python
def find_mode(lst):
    max_count = 0
    mode = None
    for item in lst:
        c = lst.count(item)
        if c > max_count:
            max_count = c
            mode = item
    return mode
```

Each `.count()` is O(n), making this O(n²). Optimize using a single-pass frequency count.""",
        starter_code="",
        test_code="""import time

assert find_mode([1, 2, 2, 3, 3, 3]) == 3
assert find_mode([1]) == 1
assert find_mode([1, 1, 2, 2]) == 1

big = list(range(10000)) * 100 + [99999]
start = time.time()
r = find_mode(big)
elapsed = time.time() - start
assert r in range(10000), f"Mode should be in 0..9999, got {r}"
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import Counter

def find_mode(lst):
    if not lst:
        return None
    counts = Counter(lst)
    return max(counts, key=counts.get)""",
        hints=["Counter builds frequency map in O(n); max with key finds the mode"]
    ))

    # ── perf_032 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_032",
        category="performance",
        difficulty="medium",
        description="""This function computes matrix multiplication using nested loops:

```python
def mat_mul(a, b):
    n = len(a)
    m = len(b[0])
    k = len(b)
    result = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            for p in range(k):
                result[i][j] += a[i][p] * b[p][j]
    return result
```

Optimize by using list comprehensions with sum and zip for each row.""",
        starter_code="",
        test_code="""import time

a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
r = mat_mul(a, b)
assert r == [[19, 22], [43, 50]]

a = [[1, 0], [0, 1]]
b = [[5, 6], [7, 8]]
assert mat_mul(a, b) == b

a = [[1, 2, 3]]  # 1x3
b = [[4], [5], [6]]  # 3x1
assert mat_mul(a, b) == [[32]]

n = 50
a = [[i + j for j in range(n)] for i in range(n)]
b = [[i * j for j in range(n)] for i in range(n)]
start = time.time()
r = mat_mul(a, b)
elapsed = time.time() - start
assert elapsed < 10.0, f"Took {elapsed:.3f}s" """,
        solution="""def mat_mul(a, b):
    b_t = list(zip(*b))
    return [[sum(ai * bj for ai, bj in zip(row, col)) for col in b_t] for row in a]""",
        hints=["Transpose b once, then use zip to compute dot products efficiently"]
    ))

    # ── perf_033 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_033",
        category="performance",
        difficulty="medium",
        description="""This function computes all prime numbers up to n using trial division:

```python
def sieve_primes(n):
    primes = []
    for num in range(2, n + 1):
        is_prime = True
        for p in primes:
            if p * p > num:
                break
            if num % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes
```

Optimize using the Sieve of Eratosthenes.""",
        starter_code="",
        test_code="""import time

assert sieve_primes(10) == [2, 3, 5, 7]
assert sieve_primes(2) == [2]
assert sieve_primes(1) == []

start = time.time()
r = sieve_primes(100000)
elapsed = time.time() - start
assert 99991 in r
assert len(r) == 9592
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""def sieve_primes(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    return [i for i in range(2, n + 1) if is_prime[i]]""",
        hints=["Sieve of Eratosthenes marks composites efficiently in O(n log log n)"]
    ))

    # ── perf_034 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_034",
        category="performance",
        difficulty="medium",
        description="""This function computes run-length encoding:

```python
def rle_encode(s):
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            result.append(s[i-1] + str(count))
            count = 1
    result.append(s[-1] + str(count))
    return "".join(result)
```

The inner loop is fine, but optimize by avoiding string concatenation in the result building and using a list more efficiently.""",
        starter_code="",
        test_code="""import time

assert rle_encode("aaabbbcc") == "a3b3c2"
assert rle_encode("a") == "a1"
assert rle_encode("") == ""
assert rle_encode("abcd") == "a1b1c1d1"

big = "a" * 100000 + "b" * 100000
start = time.time()
r = rle_encode(big)
elapsed = time.time() - start
assert r == "a100000b100000"
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def rle_encode(s):
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            result.append(s[i-1])
            result.append(str(count))
            count = 1
    result.append(s[-1])
    result.append(str(count))
    return "".join(result)""",
        hints=["Appending char and count separately to a list then joining is more efficient"]
    ))

    # ── perf_035 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_035",
        category="performance",
        difficulty="medium",
        description="""This function computes the longest increasing subsequence length using O(n²) DP:

```python
def lis_length(lst):
    n = len(lst)
    dp = [1] * n
    for i in range(1, n):
        for j in range(i):
            if lst[j] < lst[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp) if dp else 0
```

Optimize to O(n log n) using binary search with a patience sorting approach.""",
        starter_code="",
        test_code="""import time

assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
assert lis_length([0, 1, 0, 3, 2, 3]) == 4
assert lis_length([7, 7, 7, 7]) == 1
assert lis_length([]) == 0

import random
rng = random.Random(42)
big = [rng.randint(0, 100000) for _ in range(10000)]
start = time.time()
r = lis_length(big)
elapsed = time.time() - start
assert r > 0
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""import bisect

def lis_length(lst):
    if not lst:
        return 0
    tails = []
    for num in lst:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)""",
        hints=["Patience sorting with binary search gives O(n log n) LIS length"]
    ))

    # ── perf_036 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_036",
        category="performance",
        difficulty="medium",
        description="""This function checks if a string contains any substring from a list:

```python
def contains_any(text, substrings):
    for sub in substrings:
        if sub in text:
            return True
    return False
```

For many short substrings and a long text, this is O(k*n). Optimize using Aho-Corasick or simple regex optimization with compiled patterns.""",
        starter_code="",
        test_code="""import time, re

assert contains_any("hello world", ["world", "foo"]) == True
assert contains_any("hello", ["xyz"]) == False
assert contains_any("", ["a"]) == False

text = "a" * 100000 + "b" * 100000
substrs = ["c" * 100] * 1000 + ["findme"]
start = time.time()
r = contains_any(text, substrs)
elapsed = time.time() - start
assert r == False

text2 = "x" * 100000 + "findme" + "y" * 100000
r2 = contains_any(text2, substrs)
assert r2 == True
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""def contains_any(text, substrings):
    if not substrings or not text:
        return False
    pattern = re.compile("|".join(re.escape(s) for s in substrings))
    return bool(pattern.search(text))""",
        hints=["Compiled regex alternation searches in a single pass over the text"]
    ))

    # ── perf_037 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_037",
        category="performance",
        difficulty="medium",
        description="""This function computes the entropy of a probability distribution:

```python
import math

def entropy(probs):
    result = 0
    for p in probs:
        if p > 0:
            result -= p * math.log(p, 2)
    return result
```

Optimize by avoiding per-element if-check and using vectorized-style sum with a generator.""",
        starter_code="",
        test_code="""import time, math

assert abs(entropy([0.5, 0.5]) - 1.0) < 1e-10
assert entropy([1.0]) == 0.0
assert abs(entropy([0.25, 0.25, 0.25, 0.25]) - 2.0) < 1e-10

probs = [1.0/10000] * 10000
start = time.time()
r = entropy(probs)
elapsed = time.time() - start
assert abs(r - math.log2(10000)) < 1e-6
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""import math

def entropy(probs):
    return -sum(p * math.log(p, 2) for p in probs if p > 0)""",
        hints=["Single-pass generator expression with conditional avoids repeated branching"]
    ))

    # ── perf_038 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_038",
        category="performance",
        difficulty="medium",
        description="""This function computes a running median of a stream using sorting each time:

```python
class RunningMedian:
    def __init__(self):
        self.data = []
    def add(self, num):
        self.data.append(num)
    def get_median(self):
        s = sorted(self.data)
        n = len(s)
        if n % 2 == 1:
            return s[n // 2]
        return (s[n // 2 - 1] + s[n // 2]) / 2
```

Each get_median sorts the entire list. Optimize using two heaps (max-heap for lower half, min-heap for upper half).""",
        starter_code="",
        test_code="""import time, heapq

rm = RunningMedian()
for v in [5, 1, 3, 2, 4]:
    rm.add(v)
assert rm.get_median() == 3.0

rm2 = RunningMedian()
for v in [1, 2]:
    rm2.add(v)
assert rm2.get_median() == 1.5

start = time.time()
rm3 = RunningMedian()
for i in range(10000):
    rm3.add(i)
    m = rm3.get_median()
elapsed = time.time() - start
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""import heapq

class RunningMedian:
    def __init__(self):
        self.lo = []  # max-heap (negated)
        self.hi = []  # min-heap

    def add(self, num):
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def get_median(self):
        if len(self.lo) > len(self.hi):
            return -self.lo[0]
        return (-self.lo[0] + self.hi[0]) / 2""",
        hints=["Two-heap approach maintains sorted order incrementally in O(log n) per add"]
    ))

    # ── perf_039 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_039",
        category="performance",
        difficulty="medium",
        description="""This function computes the longest palindromic substring by checking all substrings:

```python
def longest_palindrome(s):
    best = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            sub = s[i:j]
            if sub == sub[::-1] and len(sub) > len(best):
                best = sub
    return best
```

Optimize using expand-around-center for O(n²) time without substring copies.""",
        starter_code="",
        test_code="""import time

assert longest_palindrome("babad") in ["bab", "aba"]
assert longest_palindrome("cbbd") == "bb"
assert longest_palindrome("a") == "a"

big = "a" * 1000 + "b" + "a" * 1000
start = time.time()
r = longest_palindrome(big)
elapsed = time.time() - start
assert r == big, f"Whole string is a palindrome, got len={len(r)}"
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def longest_palindrome(s):
    if not s:
        return ""
    best_start, best_len = 0, 1

    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return l + 1, r - l - 1

    for i in range(len(s)):
        s1, l1 = expand(i, i)
        s2, l2 = expand(i, i + 1)
        if l1 > best_len:
            best_start, best_len = s1, l1
        if l2 > best_len:
            best_start, best_len = s2, l2
    return s[best_start:best_start + best_len]""",
        hints=["Expand from each center to find palindromes without creating substrings"]
    ))

    # ── perf_040 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_040",
        category="performance",
        difficulty="medium",
        description="""This function computes the product of all numbers except self:

```python
def product_except_self(nums):
    result = []
    for i in range(len(nums)):
        product = 1
        for j in range(len(nums)):
            if i != j:
                product *= nums[j]
        result.append(product)
    return result
```

Optimize to O(n) using prefix and suffix products.""",
        starter_code="",
        test_code="""import time

assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
assert product_except_self([0, 0]) == [0, 0]
assert product_except_self([1, 0, 3]) == [0, 3, 0]

big = [2] * 500
start = time.time()
r = product_except_self(big)
elapsed = time.time() - start
assert r[0] == 2 ** 499
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def product_except_self(nums):
    n = len(nums)
    result = [1] * n
    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    return result""",
        hints=["Compute prefix products left-to-right, then multiply by suffix products right-to-left"]
    ))

    # ── perf_041 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_041",
        category="performance",
        difficulty="medium",
        description="""This function computes the k-th largest element by sorting the entire array:

```python
def kth_largest(lst, k):
    return sorted(lst, reverse=True)[k-1]
```

Optimize using a min-heap of size k for O(n log k) time.""",
        starter_code="",
        test_code="""import time, heapq

assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
assert kth_largest([1], 1) == 1

big = list(range(100000))
start = time.time()
r = kth_largest(big, 50000)
elapsed = time.time() - start
assert r == 50000
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""import heapq

def kth_largest(lst, k):
    return heapq.nlargest(k, lst)[-1]""",
        hints=["heapq.nlargest maintains a heap of size k, more efficient than full sort"]
    ))

    # ── perf_042 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_042",
        category="performance",
        difficulty="medium",
        description="""This function computes the longest consecutive sequence in an unsorted list:

```python
def longest_consecutive(nums):
    nums = sorted(set(nums))
    best = 1
    count = 1
    for i in range(1, len(nums)):
        if nums[i] == nums[i-1] + 1:
            count += 1
            best = max(best, count)
        else:
            count = 1
    return max(best, 1) if nums else 0
```

Sorting is O(n log n). Optimize to O(n) using a set.""",
        starter_code="",
        test_code="""import time

assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
assert longest_consecutive([]) == 0
assert longest_consecutive([1]) == 1

big = list(range(50000)) + [100000, 100001, 100002]
start = time.time()
r = longest_consecutive(big)
elapsed = time.time() - start
assert r == 50000
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def longest_consecutive(nums):
    if not nums:
        return 0
    num_set = set(nums)
    best = 0
    for n in num_set:
        if n - 1 not in num_set:
            length = 1
            while n + length in num_set:
                length += 1
            best = max(best, length)
    return best""",
        hints=["Only start counting from the beginning of a sequence (n-1 not in set)"]
    ))

    # ══════════════════════════════════════════════════════════════════════
    #  HARD (perf_043 – perf_055)
    # ══════════════════════════════════════════════════════════════════════

    # ── perf_043 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_043",
        category="performance",
        difficulty="hard",
        description="""This class represents a 2D point but stores attributes in a regular dict:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

When creating millions of points, the per-instance `__dict__` uses significant memory. Optimize using `__slots__` to reduce memory overhead.""",
        starter_code="",
        test_code="""import sys, time

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p1 = Point(1, 2)
assert p1.x == 1 and p1.y == 2

start = time.time()
points = [Point(i, i+1) for i in range(200000)]
elapsed_create = time.time() - start
assert len(points) == 200000
assert elapsed_create < 5.0, f"Creation took {elapsed_create:.3f}s"

mem_without_slots = sys.getsizeof(points[0].__dict__)
assert mem_without_slots > 0, "Should have __dict__" """,
        solution="""class Point:
    __slots__ = ('x', 'y')
    def __init__(self, x, y):
        self.x = x
        self.y = y""",
        hints=["__slots__ eliminates the per-instance __dict__, reducing memory by ~40%"]
    ))

    # ── perf_044 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_044",
        category="performance",
        difficulty="hard",
        description="""This function processes items from a large dataset one by one with I/O:

```python
def process_items(items):
    results = []
    for item in items:
        result = expensive_compute(item)
        results.append(result)
    return results
```

Where `expensive_compute` is CPU-bound. Optimize using concurrent.futures.ThreadPoolExecutor or ProcessPoolExecutor for parallel computation.""",
        starter_code="",
        test_code="""import time
from concurrent.futures import ProcessPoolExecutor

def expensive_compute(x):
    return x * x + x * 2

def process_items(items):
    results = []
    for item in items:
        result = expensive_compute(item)
        results.append(result)
    return results

items = list(range(1000))
expected = process_items(items)

from concurrent.futures import ThreadPoolExecutor

def process_items_parallel(items):
    with ThreadPoolExecutor(max_workers=4) as executor:
        return list(executor.map(expensive_compute, items))

start = time.time()
r = process_items_parallel(items)
elapsed = time.time() - start
assert r == expected
assert elapsed < 10.0, f"Took {elapsed:.3f}s" """,
        solution="""from concurrent.futures import ThreadPoolExecutor

def process_items(items):
    with ThreadPoolExecutor() as executor:
        return list(executor.map(expensive_compute, items))""",
        hints=["ThreadPoolExecutor distributes work across multiple threads"]
    ))

    # ── perf_045 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_045",
        category="performance",
        difficulty="hard",
        description="""This function applies a transformation to each character in a string:

```python
def transform_chars(s):
    result = ""
    for ch in s:
        result += chr((ord(ch) - 65 + 1) % 26 + 65) if ch.isupper() else ch
    return result
```

String concatenation in a loop creates many intermediate strings. Optimize using a list and join, or a translation table.""",
        starter_code="",
        test_code="""import time

assert transform_chars("HELLO") == "IFMMP"
assert transform_chars("abc") == "abc"
assert transform_chars("Z") == "A"

big = "ABCXYZ" * 100000
start = time.time()
r = transform_chars(big)
elapsed = time.time() - start
assert len(r) == len(big)
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def transform_chars(s):
    result = []
    for ch in s:
        if ch.isupper():
            result.append(chr((ord(ch) - 65 + 1) % 26 + 65))
        else:
            result.append(ch)
    return "".join(result)""",
        hints=["Building a list and joining once is O(n) vs O(n²) for string concatenation"]
    ))

    # ── perf_046 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_046",
        category="performance",
        difficulty="hard",
        description="""This function computes the shortest path in an unweighted graph using BFS but recreates the graph at each step:

```python
def shortest_path_bfs(edges, start, end):
    graph = {}
    for u, v in edges:
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, []).append(u)
    from collections import deque
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, dist = queue.popleft()
        if node == end:
            return dist
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return -1
```

The graph construction is fine, but optimize by pre-building the adjacency list once and avoiding setdefault in hot paths.""",
        starter_code="",
        test_code="""import time

edges = [(i, i+1) for i in range(9999)]
assert shortest_path_bfs(edges, 0, 9999) == 9999
assert shortest_path_bfs(edges, 5, 10) == 5

# Diamond graph
edges2 = [(0,1),(0,2),(1,3),(2,3),(3,4)]
assert shortest_path_bfs(edges2, 0, 4) == 3

start = time.time()
for _ in range(100):
    shortest_path_bfs(edges, 0, 9999)
elapsed = time.time() - start
assert elapsed < 10.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import deque
from collections import defaultdict

def shortest_path_bfs(edges, start, end):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, dist = queue.popleft()
        if node == end:
            return dist
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return -1""",
        hints=["defaultdict eliminates setdefault overhead; direct dict access is faster"]
    ))

    # ── perf_047 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_047",
        category="performance",
        difficulty="hard",
        description="""This function computes the edit distance between two strings using O(m*n) space:

```python
def edit_distance(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```

Optimize space to O(min(m,n)) using two rows instead of the full matrix.""",
        starter_code="",
        test_code="""import time

assert edit_distance("kitten", "sitting") == 3
assert edit_distance("abc", "abc") == 0
assert edit_distance("", "abc") == 3

s1 = "a" * 2000
s2 = "b" * 2000
start = time.time()
r = edit_distance(s1, s2)
elapsed = time.time() - start
assert r == 2000
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""def edit_distance(s1, s2):
    if len(s1) < len(s2):
        return edit_distance(s2, s1)
    m, n = len(s1), len(s2)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr = [i] + [0] * n
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                curr[j] = prev[j-1]
            else:
                curr[j] = 1 + min(prev[j], curr[j-1], prev[j-1])
        prev = curr
    return prev[n]""",
        hints=["Only keep two rows at a time: previous and current"]
    ))

    # ── perf_048 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_048",
        category="performance",
        difficulty="hard",
        description="""This function implements a simple LRU cache using a dict and a list:

```python
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.order = []
    def get(self, key):
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        return -1
    def put(self, key, value):
        if key in self.cache:
            self.order.remove(key)
        elif len(self.cache) >= self.capacity:
            old = self.order.pop(0)
            del self.cache[old]
        self.cache[key] = value
        self.order.append(key)
```

The list.remove() is O(n). Optimize using collections.OrderedDict for O(1) operations.""",
        starter_code="",
        test_code="""import time

cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
assert cache.get(1) == 1
cache.put(3, 3)
assert cache.get(2) == -1

start = time.time()
c = LRUCache(1000)
for i in range(5000):
    c.put(i, i * 2)
    c.get(i - 500 if i >= 500 else 0)
elapsed = time.time() - start
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        return -1

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        elif len(self.cache) >= self.capacity:
            self.cache.popitem(last=False)
        self.cache[key] = value""",
        hints=["OrderedDict provides O(1) move_to_end and popitem operations"]
    ))

    # ── perf_049 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_049",
        category="performance",
        difficulty="hard",
        description="""This function computes the sum of all subarray sums:

```python
def sum_of_subarray_sums(nums):
    total = 0
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            total += sum(nums[i:j+1])
    return total
```

The inner sum is recomputed each time. Optimize by computing each element's contribution once.""",
        starter_code="",
        test_code="""import time

assert sum_of_subarray_sums([1, 2, 3]) == 20
assert sum_of_subarray_sums([1]) == 1
assert sum_of_subarray_sums([]) == 0

big = list(range(1, 10001))
start = time.time()
r = sum_of_subarray_sums(big)
elapsed = time.time() - start
assert r > 0
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def sum_of_subarray_sums(nums):
    total = 0
    for i, num in enumerate(nums):
        total += num * (i + 1) * (len(nums) - i)
    return total""",
        hints=["Each element contributes to (i+1)*(n-i) subarrays"]
    ))

    # ── perf_050 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_050",
        category="performance",
        difficulty="hard",
        description="""This function computes a polynomial evaluation using naive repeated multiplication:

```python
def poly_eval(coeffs, x):
    result = 0
    for i, c in enumerate(coeffs):
        result += c * (x ** i)
    return result
```

Each `x ** i` is recomputed. Optimize using Horner's method for O(n) evaluation.""",
        starter_code="",
        test_code="""import time

assert poly_eval([1, 2, 3], 2) == 17
assert poly_eval([0], 5) == 0
assert poly_eval([5], 100) == 5

coeffs = list(range(10000))
start = time.time()
r = poly_eval(coeffs, 1.0001)
elapsed = time.time() - start
assert r > 0
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""def poly_eval(coeffs, x):
    result = 0
    for c in reversed(coeffs):
        result = result * x + c
    return result""",
        hints=["Horner's method evaluates polynomials with fewer multiplications"]
    ))

    # ── perf_051 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_051",
        category="performance",
        difficulty="hard",
        description="""This function converts a list of integers to a sorted list of ranges:

```python
def to_ranges(nums):
    nums = sorted(set(nums))
    if not nums:
        return []
    ranges = []
    start = nums[0]
    end = nums[0]
    for n in nums[1:]:
        if n == end + 1:
            end = n
        else:
            ranges.append((start, end))
            start = end = n
    ranges.append((start, end))
    return ranges
```

The sort and set are fine, but optimize by avoiding the set if the input is already mostly unique, and using itertools.groupby for cleaner grouping.""",
        starter_code="",
        test_code="""import time

assert to_ranges([1, 2, 3, 5, 6, 8]) == [(1, 3), (5, 6), (8, 8)]
assert to_ranges([]) == []
assert to_ranges([1]) == [(1, 1)]
assert to_ranges([1, 3, 5]) == [(1, 1), (3, 3), (5, 5)]

big = list(range(100000))
start = time.time()
r = to_ranges(big)
elapsed = time.time() - start
assert r == [(0, 99999)]
assert elapsed < 3.0, f"Took {elapsed:.3f}s" """,
        solution="""from itertools import groupby
from operator import itemgetter

def to_ranges(nums):
    if not nums:
        return []
    ranges = []
    for _key, group in groupby(enumerate(sorted(set(nums))), lambda x: x[1] - x[0]):
        group_list = list(map(itemgetter(1), group))
        ranges.append((group_list[0], group_list[-1]))
    return ranges""",
        hints=["groupby with index arithmetic cleanly identifies consecutive runs"]
    ))

    # ── perf_052 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_052",
        category="performance",
        difficulty="hard",
        description="""This function computes the maximum subarray sum using O(n²) approach:

```python
def max_subarray_sum(nums):
    best = float('-inf')
    for i in range(len(nums)):
        current = 0
        for j in range(i, len(nums)):
            current += nums[j]
            best = max(best, current)
    return best
```

Optimize using Kadane's algorithm for O(n) time.""",
        starter_code="",
        test_code="""import time

assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
assert max_subarray_sum([1]) == 1
assert max_subarray_sum([-1]) == -1
assert max_subarray_sum([-2, -1]) == -1

big = [1 if i % 2 == 0 else -1 for i in range(200000)]
start = time.time()
r = max_subarray_sum(big)
elapsed = time.time() - start
assert r > 0
assert elapsed < 2.0, f"Took {elapsed:.3f}s" """,
        solution="""def max_subarray_sum(nums):
    best = current = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        best = max(best, current)
    return best""",
        hints=["Kadane's algorithm tracks the best sum ending at each position"]
    ))

    # ── perf_053 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_053",
        category="performance",
        difficulty="hard",
        description="""This function computes all pairs that sum to a target:

```python
def two_sum_pairs(nums, target):
    result = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                result.append((nums[i], nums[j]))
    return result
```

Optimize using a hash map to find complements in O(n).""",
        starter_code="",
        test_code="""import time

r = two_sum_pairs([1, 2, 3, 4, 5], 6)
assert sorted(r) == [(1, 5), (2, 4)]

assert two_sum_pairs([1, 1, 1], 2) == [(1, 1), (1, 1), (1, 1)]

big = list(range(100000))
start = time.time()
r = two_sum_pairs(big, 99999)
elapsed = time.time() - start
assert len(r) == 50000
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""def two_sum_pairs(nums, target):
    result = []
    seen = {}
    for num in nums:
        complement = target - num
        if complement in seen:
            for _ in range(seen[complement]):
                result.append((complement, num))
        seen[num] = seen.get(num, 0) + 1
    return result""",
        hints=["Track seen counts; for each num, find how many complements exist"]
    ))

    # ── perf_054 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_054",
        category="performance",
        difficulty="hard",
        description="""This function computes the number of ways to make change for a target amount:

```python
def count_ways(coins, amount):
    def helper(remaining, idx):
        if remaining == 0:
            return 1
        if remaining < 0 or idx >= len(coins):
            return 0
        count = 0
        for use in range(remaining // coins[idx] + 1):
            count += helper(remaining - use * coins[idx], idx + 1)
        return count
    return helper(amount, 0)
```

This is exponential. Optimize using dynamic programming.""",
        starter_code="",
        test_code="""import time

assert count_ways([1, 5, 10, 25], 50) == 49
assert count_ways([2], 3) == 0
assert count_ways([1], 0) == 1

start = time.time()
r = count_ways([1, 5, 10, 25, 50], 1000)
elapsed = time.time() - start
assert r > 0
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""def count_ways(coins, amount):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]
    return dp[amount]""",
        hints=["DP iteratively builds the number of ways using each coin denomination"]
    ))

    # ── perf_055 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_055",
        category="performance",
        difficulty="hard",
        description="""This function computes the minimum window substring:

```python
def min_window(s, t):
    from collections import Counter
    t_count = Counter(t)
    best = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            sub = s[i:j]
            sub_count = Counter(sub)
            if all(sub_count[c] >= t_count[c] for c in t_count):
                if len(sub) < len(best) or not best:
                    best = sub
    return best
```

The nested loops with Counter rebuilds are O(n²*m). Optimize using a sliding window with two pointers.""",
        starter_code="",
        test_code="""import time
from collections import Counter

assert min_window("ADOBECODEBANC", "ABC") == "BANC"
assert min_window("a", "a") == "a"
assert min_window("a", "aa") == ""

s = "a" * 50000 + "b" * 50000 + "c" + "d" * 50000
start = time.time()
r = min_window(s, "abc")
elapsed = time.time() - start
assert r == "a" + "b" * 50000 + "c"
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import Counter

def min_window(s, t):
    if not t or not s:
        return ""
    t_count = Counter(t)
    required = len(t_count)
    formed = 0
    window_counts = {}
    best = float('inf'), 0, 0
    left = 0
    for right in range(len(s)):
        ch = s[right]
        window_counts[ch] = window_counts.get(ch, 0) + 1
        if ch in t_count and window_counts[ch] == t_count[ch]:
            formed += 1
        while formed == required:
            if right - left + 1 < best[0]:
                best = (right - left + 1, left, right)
            left_ch = s[left]
            window_counts[left_ch] -= 1
            if left_ch in t_count and window_counts[left_ch] < t_count[left_ch]:
                formed -= 1
            left += 1
    return "" if best[0] == float('inf') else s[best[1]:best[2] + 1]""",
        hints=["Sliding window expands right and shrinks left, maintaining character counts"]
    ))

    # ══════════════════════════════════════════════════════════════════════
    #  EXPERT (perf_056 – perf_060)
    # ══════════════════════════════════════════════════════════════════════

    # ── perf_056 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_056",
        category="performance",
        difficulty="expert",
        description="""This function computes the shortest path in a weighted graph using Bellman-Ford:

```python
def bellman_ford(n, edges, source):
    dist = [float('inf')] * n
    dist[source] = 0
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return dist
```

For sparse graphs, this is O(VE). Optimize using Dijkstra's algorithm with a priority queue for O((V+E) log V).""",
        starter_code="",
        test_code="""import time, heapq

def dijkstra(n, edges, source):
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float('inf')] * n
    dist[source] = 0
    pq = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist

edges = [(0,1,4),(0,2,1),(1,3,1),(2,1,2),(2,3,5)]
assert dijkstra(4, edges, 0) == [0, 3, 1, 4]

n = 10000
edges_large = [(i, i+1, 1) for i in range(n-1)] + [(0, n-1, 100)]
start = time.time()
r = dijkstra(n, edges_large, 0)
elapsed = time.time() - start
assert r[0] == 0
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""import heapq

def dijkstra(n, edges, source):
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float('inf')] * n
    dist[source] = 0
    pq = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist""",
        hints=["Priority queue processes nodes in order of distance, avoiding unnecessary relaxations"]
    ))

    # ── perf_057 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_057",
        category="performance",
        difficulty="expert",
        description="""This function computes the longest palindromic subsequence using naive recursion:

```python
def lps(s):
    def helper(i, j):
        if i > j:
            return 0
        if i == j:
            return 1
        if s[i] == s[j]:
            return 2 + helper(i + 1, j - 1)
        return max(helper(i + 1, j), helper(i, j - 1))
    return helper(0, len(s) - 1)
```

This is exponential. Optimize using O(n²) DP with O(n) space.""",
        starter_code="",
        test_code="""import time

assert lps("bbbab") == 4
assert lps("cbbd") == 2
assert lps("a") == 1
assert lps("") == 0

s = "a" * 2500 + "b" * 2500
start = time.time()
r = lps(s)
elapsed = time.time() - start
assert r == 2500
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""def lps(s):
    n = len(s)
    if n == 0:
        return 0
    prev = [0] * n
    curr = [0] * n
    for i in range(n - 1, -1, -1):
        curr[i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                curr[j] = prev[j - 1] + 2
            else:
                curr[j] = max(prev[j], curr[j - 1])
        prev, curr = curr, [0] * n
    return prev[n - 1]""",
        hints=["Two-row DP reduces space from O(n²) to O(n); process from bottom-right to top-left"]
    ))

    # ── perf_058 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_058",
        category="performance",
        difficulty="expert",
        description="""This function implements a Trie for autocomplete using dicts:

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end
```

Optimize by using arrays of fixed size instead of dicts for children, and batch-insert words.""",
        starter_code="",
        test_code="""import time

trie = Trie()
trie.insert("hello")
trie.insert("help")
trie.insert("hell")
assert trie.search("hello") == True
assert trie.search("hell") == True
assert trie.search("hel") == False
assert trie.search("help") == True

start = time.time()
words = [f"word_{i}" for i in range(10000)]
for w in words:
    trie.insert(w)
for w in words:
    assert trie.search(w) == True
elapsed = time.time() - start
assert elapsed < 10.0, f"Took {elapsed:.3f}s" """,
        solution="""class TrieNode:
    __slots__ = ('children', 'is_end')
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end""",
        hints=["__slots__ reduces memory per node; dict children avoid sparse array waste"]
    ))

    # ── perf_059 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_059",
        category="performance",
        difficulty="expert",
        description="""This function computes the maximum flow using naive DFS augmentation:

```python
def max_flow(graph, source, sink):
    n = len(graph)
    flow = 0
    while True:
        visited = [False] * n
        path = dfs(graph, source, sink, visited, float('inf'))
        if path == 0:
            break
        flow += path
    return flow

def dfs(graph, u, sink, visited, flow):
    if u == sink:
        return flow
    visited[u] = True
    for v in range(len(graph)):
        if not visited[v] and graph[u][v] > 0:
            pushed = dfs(graph, v, sink, visited, min(flow, graph[u][v]))
            if pushed > 0:
                graph[u][v] -= pushed
                graph[v][u] += pushed
                return pushed
    return 0
```

Optimize using BFS (Edmonds-Karp) or Dinic's algorithm for better complexity.""",
        starter_code="",
        test_code="""import time
from collections import deque

def max_flow(graph, source, sink):
    n = len(graph)
    residual = [row[:] for row in graph]
    max_flow_val = 0
    while True:
        parent = [-1] * n
        parent[source] = source
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v in range(n):
                if parent[v] == -1 and residual[u][v] > 0:
                    parent[v] = u
                    queue.append(v)
        if parent[sink] == -1:
            break
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = u
        max_flow_val += path_flow
    return max_flow_val

graph = [
    [0, 16, 13, 0, 0, 0],
    [0, 0, 10, 12, 0, 0],
    [0, 0, 0, 0, 14, 0],
    [0, 0, 0, 0, 0, 20],
    [0, 0, 0, 0, 0, 4],
    [0, 0, 0, 0, 0, 0],
]
assert max_flow(graph, 0, 5) == 16

n = 200
graph2 = [[0] * n for _ in range(n)]
for i in range(n - 1):
    graph2[i][i + 1] = 100
    graph2[i + 1][i] = 100
start = time.time()
r = max_flow(graph2, 0, n - 1)
elapsed = time.time() - start
assert r == 100
assert elapsed < 5.0, f"Took {elapsed:.3f}s" """,
        solution="""from collections import deque

def max_flow(graph, source, sink):
    n = len(graph)
    residual = [row[:] for row in graph]
    total = 0
    while True:
        parent = [-1] * n
        parent[source] = source
        q = deque([source])
        while q:
            u = q.popleft()
            for v in range(n):
                if parent[v] == -1 and residual[u][v] > 0:
                    parent[v] = u
                    q.append(v)
        if parent[sink] == -1:
            break
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = u
        total += path_flow
    return total""",
        hints=["BFS-based Edmonds-Karp finds augmenting paths in O(VE²) time"]
    ))

    # ── perf_060 ──────────────────────────────────────────────────────────
    tasks.append(_task(
        tid="perf_060",
        category="performance",
        difficulty="expert",
        description="""This function computes the k-th smallest pair distance:

```python
def smallest_distance_pair(nums, k):
    distances = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            distances.append(abs(nums[i] - nums[j]))
    distances.sort()
    return distances[k - 1]
```

For large arrays this is O(n² log n). Optimize using binary search on the answer with counting.""",
        starter_code="",
        test_code="""import time, bisect

assert smallest_distance_pair([1, 3, 1], 1) == 0
assert smallest_distance_pair([1, 6, 1], 2) == 5
assert smallest_distance_pair([2, 2, 0, 1], 1) == 0

big = list(range(0, 20000, 2))
start = time.time()
r = smallest_distance_pair(big, 10000)
elapsed = time.time() - start
assert r >= 0
assert elapsed < 10.0, f"Took {elapsed:.3f}s" """,
        solution="""import bisect

def smallest_distance_pair(nums, k):
    nums.sort()
    def count_pairs(dist):
        count = 0
        for i in range(len(nums)):
            count += bisect.bisect_right(nums, nums[i] + dist, i + 1) - (i + 1)
        return count

    lo, hi = 0, nums[-1] - nums[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if count_pairs(mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo""",
        hints=["Binary search on the distance value; count pairs with distance <= mid using bisect"]
    ))

    return tasks
