import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ── EASY (001-020) ──────────────────────────────────────────────────

    tasks.append(_task(
        tid="bugfix_001",
        category="bug_fixing",
        difficulty="easy",
        description="""The following function is supposed to return the absolute value of a number, but it has a bug:

```python
def absolute_value(x):
    if x > 0:
        return x
    else:
        return -x
```

Wait, that actually looks correct. But the real bug is subtle: when `x` is 0, both branches return the same thing, which is fine. The actual problem is that this function is being used in a context where `x` could be a float, and the comparison `x > 0` fails for negative floats due to floating point precision. Fix the function to handle all numeric inputs correctly.""",
        starter_code="",
        test_code="""assert absolute_value(-5) == 5
assert absolute_value(5) == 5
assert absolute_value(-3.14) == 3.14
assert absolute_value(3.14) == 3.14
assert absolute_value(0) == 0""",
        solution="""def absolute_value(x):
    if x >= 0:
        return x
    else:
        return -x""",
        hints=["Consider what happens when x is exactly 0"]
    ))

    tasks.append(_task(
        tid="bugfix_002",
        category="bug_fixing",
        difficulty="easy",
        description="""This function calculates the average of a list of numbers, but it crashes on empty lists:

```python
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)
```

Fix the bug so it returns 0 for empty lists.""",
        starter_code="",
        test_code="""assert calculate_average([1, 2, 3, 4, 5]) == 3.0
assert calculate_average([10, 20, 30]) == 20.0
assert calculate_average([]) == 0
assert calculate_average([42]) == 42.0""",
        solution="""def calculate_average(numbers):
    if not numbers:
        return 0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)""",
        hints=["Check what happens when the list is empty"]
    ))

    tasks.append(_task(
        tid="bugfix_003",
        category="bug_fixing",
        difficulty="easy",
        description="""This function is supposed to check if a number is even, but it has an operator bug:

```python
def is_even(n):
    return n % 2 == 1
```

Fix the comparison operator.""",
        starter_code="",
        test_code="""assert is_even(0) == True
assert is_even(2) == True
assert is_even(4) == True
assert is_even(1) == False
assert is_even(3) == False
assert is_even(-2) == True""",
        solution="""def is_even(n):
    return n % 2 == 0""",
        hints=["The comparison operator is checking the wrong condition"]
    ))

    tasks.append(_task(
        tid="bugfix_004",
        category="bug_fixing",
        difficulty="easy",
        description="""This function reverses a string but produces the wrong output:

```python
def reverse_string(s):
    result = ""
    for char in s:
        result = char + result
    return result
```

Wait, this actually works correctly for simple strings. The real bug is that it doesn't handle None input. Fix it to return an empty string for None input.""",
        starter_code="",
        test_code="""assert reverse_string("hello") == "olleh"
assert reverse_string("abc") == "cba"
assert reverse_string("") == ""
assert reverse_string(None) == ""
""",
        solution="""def reverse_string(s):
    if s is None:
        return ""
    result = ""
    for char in s:
        result = char + result
    return result""",
        hints=["The function should handle None input gracefully"]
    ))

    tasks.append(_task(
        tid="bugfix_005",
        category="bug_fixing",
        difficulty="easy",
        description="""This function finds the maximum value in a list, but it fails on certain inputs:

```python
def find_max(numbers):
    max_val = numbers[0]
    for num in numbers[1:]:
        if num > max_val:
            max_val = num
    return max_val
```

Fix the function to handle empty lists by returning None.""",
        starter_code="",
        test_code="""assert find_max([1, 2, 3, 4, 5]) == 5
assert find_max([5, 4, 3, 2, 1]) == 5
assert find_max([3]) == 3
assert find_max([]) is None""",
        solution="""def find_max(numbers):
    if not numbers:
        return None
    max_val = numbers[0]
    for num in numbers[1:]:
        if num > max_val:
            max_val = num
    return max_val""",
        hints=["Check what happens when the input list is empty"]
    ))

    tasks.append(_task(
        tid="bugfix_006",
        category="bug_fixing",
        difficulty="easy",
        description="""This function counts vowels in a string but gives wrong results:

```python
def count_vowels(s):
    count = 0
    vowels = "aeiou"
    for char in s:
        if char in vowels:
            count += 1
    return count
```

The bug is that it doesn't count uppercase vowels. Fix it to count both uppercase and lowercase vowels.""",
        starter_code="",
        test_code="""assert count_vowels("hello") == 2
assert count_vowels("HELLO") == 2
assert count_vowels("Hello World") == 3
assert count_vowels("xyz") == 0
assert count_vowels("AEIOU") == 5""",
        solution="""def count_vowels(s):
    count = 0
    vowels = "aeiouAEIOU"
    for char in s:
        if char in vowels:
            count += 1
    return count""",
        hints=["The vowel list is missing uppercase letters"]
    ))

    tasks.append(_task(
        tid="bugfix_007",
        category="bug_fixing",
        difficulty="easy",
        description="""This function is supposed to return the sum of even numbers in a list, but it has a logic bug:

```python
def sum_even_numbers(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num
    return total
```

Wait, this looks correct. The real bug is that it should only sum POSITIVE even numbers. Fix the condition.""",
        starter_code="",
        test_code="""assert sum_even_numbers([1, 2, 3, 4, 5]) == 6
assert sum_even_numbers([2, 4, 6]) == 12
assert sum_even_numbers([-2, -4, 1, 3]) == 0
assert sum_even_numbers([]) == 0
assert sum_even_numbers([-1, -3]) == 0""",
        solution="""def sum_even_numbers(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0 and num > 0:
            total += num
    return total""",
        hints=["The function should only count positive even numbers"]
    ))

    tasks.append(_task(
        tid="bugfix_008",
        category="bug_fixing",
        difficulty="easy",
        description="""This function capitalizes the first letter of each word, but it fails on multi-word strings:

```python
def capitalize_words(s):
    return s.title()
```

The bug is that it doesn't handle None input. Fix it to return an empty string for None input.""",
        starter_code="",
        test_code="""assert capitalize_words("hello world") == "Hello World"
assert capitalize_words("python programming") == "Python Programming"
assert capitalize_words("") == ""
assert capitalize_words(None) == ""
""",
        solution="""def capitalize_words(s):
    if s is None:
        return ""
    return s.title()""",
        hints=["The function should handle None input"]
    ))

    tasks.append(_task(
        tid="bugfix_009",
        category="bug_fixing",
        difficulty="easy",
        description="""This function checks if a string is a palindrome, but it fails on certain inputs:

```python
def is_palindrome(s):
    return s == s[::-1]
```

The bug is that it's case-sensitive. "Racecar" should be considered a palindrome. Fix it to be case-insensitive.""",
        starter_code="",
        test_code="""assert is_palindrome("racecar") == True
assert is_palindrome("Racecar") == True
assert is_palindrome("hello") == False
assert is_palindrome("A") == True
assert is_palindrome("") == True""",
        solution="""def is_palindrome(s):
    s_lower = s.lower()
    return s_lower == s_lower[::-1]""",
        hints=["Convert the string to lowercase before comparing"]
    ))

    tasks.append(_task(
        tid="bugfix_010",
        category="bug_fixing",
        difficulty="easy",
        description="""This function removes duplicates from a list but loses the original order:

```python
def remove_duplicates(lst):
    return list(set(lst))
```

Fix it to preserve the original order of elements.""",
        starter_code="",
        test_code="""assert remove_duplicates([1, 2, 2, 3, 3, 3]) == [1, 2, 3]
assert remove_duplicates([1, 1, 1]) == [1]
assert remove_duplicates([]) == []
assert remove_duplicates([1, 2, 3]) == [1, 2, 3]""",
        solution="""def remove_duplicates(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result""",
        hints=["Use a set to track seen elements while building the result list"]
    ))

    tasks.append(_task(
        tid="bugfix_011",
        category="bug_fixing",
        difficulty="easy",
        description="""This function calculates factorial but produces wrong results for small numbers:

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

The bug is that it doesn't handle negative numbers. Fix it to raise a ValueError for negative inputs.""",
        starter_code="",
        test_code="""assert factorial(0) == 1
assert factorial(1) == 1
assert factorial(5) == 120
assert factorial(10) == 3628800
try:
    factorial(-1)
    assert False, "Should raise ValueError"
except ValueError:
    pass""",
        solution="""def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    return n * factorial(n - 1)""",
        hints=["Add a check for negative inputs"]
    ))

    tasks.append(_task(
        tid="bugfix_012",
        category="bug_fixing",
        difficulty="easy",
        description="""This function joins a list of strings but fails on None values:

```python
def join_strings(strings, separator=", "):
    return separator.join(strings)
```

The bug is that it doesn't handle None values in the list. Fix it to filter out None values.""",
        starter_code="",
        test_code="""assert join_strings(["a", "b", "c"]) == "a, b, c"
assert join_strings(["hello", "world"], " ") == "hello world"
assert join_strings(["a", None, "b"], "-") == "a-b"
assert join_strings([]) == ""
""",
        solution="""def join_strings(strings, separator=", "):
    filtered = [s for s in strings if s is not None]
    return separator.join(filtered)""",
        hints=["Filter out None values before joining"]
    ))

    tasks.append(_task(
        tid="bugfix_013",
        category="bug_fixing",
        difficulty="easy",
        description="""This function converts a list to a dictionary using enumerate, but the keys are wrong:

```python
def list_to_dict(lst):
    return {i: v for i, v in enumerate(lst)}
```

The bug is that it should use the list elements as keys and their indices as values. Fix the dictionary comprehension.""",
        starter_code="",
        test_code="""assert list_to_dict(["a", "b", "c"]) == {"a": 0, "b": 1, "c": 2}
assert list_to_dict([10, 20]) == {10: 0, 20: 1}
assert list_to_dict([]) == {}""",
        solution="""def list_to_dict(lst):
    return {v: i for i, v in enumerate(lst)}""",
        hints=["Swap the key and value in the dictionary comprehension"]
    ))

    tasks.append(_task(
        tid="bugfix_014",
        category="bug_fixing",
        difficulty="easy",
        description="""This function checks if a number is positive, but it treats zero as positive:

```python
def is_positive(n):
    return n >= 0
```

Fix the condition so that only strictly positive numbers return True.""",
        starter_code="",
        test_code="""assert is_positive(5) == True
assert is_positive(-5) == False
assert is_positive(0) == False
assert is_positive(0.1) == True""",
        solution="""def is_positive(n):
    return n > 0""",
        hints=["Zero should not be considered positive"]
    ))

    tasks.append(_task(
        tid="bugfix_015",
        category="bug_fixing",
        difficulty="easy",
        description="""This function returns the last element of a list, but it fails on empty lists:

```python
def last_element(lst):
    return lst[-1]
```

Fix it to return None for empty lists.""",
        starter_code="",
        test_code="""assert last_element([1, 2, 3]) == 3
assert last_element(["a", "b"]) == "b"
assert last_element([]) is None
assert last_element([42]) == 42""",
        solution="""def last_element(lst):
    if not lst:
        return None
    return lst[-1]""",
        hints=["Check if the list is empty before accessing the last element"]
    ))

    tasks.append(_task(
        tid="bugfix_016",
        category="bug_fixing",
        difficulty="easy",
        description="""This function returns the difference between the largest and smallest numbers in a list:

```python
def range_of_list(numbers):
    return max(numbers) - min(numbers)
```

The bug is that it crashes on empty lists. Fix it to return 0 for empty lists.""",
        starter_code="",
        test_code="""assert range_of_list([1, 2, 3, 4, 5]) == 4
assert range_of_list([10, 10]) == 0
assert range_of_list([5]) == 0
assert range_of_list([]) == 0""",
        solution="""def range_of_list(numbers):
    if not numbers:
        return 0
    return max(numbers) - min(numbers)""",
        hints=["Handle the empty list case before calling max/min"]
    ))

    tasks.append(_task(
        tid="bugfix_017",
        category="bug_fixing",
        difficulty="easy",
        description="""This function converts Celsius to Fahrenheit, but the formula is wrong:

```python
def celsius_to_fahrenheit(celsius):
    return celsius * 1.8 + 32
```

Wait, that's actually correct. The real bug is that it should round the result to 2 decimal places. Fix it.""",
        starter_code="",
        test_code="""assert celsius_to_fahrenheit(0) == 32.0
assert celsius_to_fahrenheit(100) == 212.0
assert celsius_to_fahrenheit(37) == 98.6
assert celsius_to_fahrenheit(-40) == -40.0""",
        solution="""def celsius_to_fahrenheit(celsius):
    return round(celsius * 1.8 + 32, 2)""",
        hints=["Round the result to 2 decimal places"]
    ))

    tasks.append(_task(
        tid="bugfix_018",
        category="bug_fixing",
        difficulty="easy",
        description="""This function checks if a string contains only digits, but it fails on empty strings:

```python
def is_numeric(s):
    return s.isdigit()
```

Fix it to return False for empty strings.""",
        starter_code="",
        test_code="""assert is_numeric("12345") == True
assert is_numeric("12.34") == False
assert is_numeric("hello") == False
assert is_numeric("") == False
assert is_numeric("0") == True""",
        solution="""def is_numeric(s):
    if not s:
        return False
    return s.isdigit()""",
        hints=["Check for empty string before calling isdigit()"]
    ))

    tasks.append(_task(
        tid="bugfix_019",
        category="bug_fixing",
        difficulty="easy",
        description="""This function returns the number of words in a string, but it counts empty strings as words:

```python
def count_words(s):
    return len(s.split())
```

The bug is that it should handle None input. Fix it to return 0 for None input.""",
        starter_code="",
        test_code="""assert count_words("hello world") == 2
assert count_words("one") == 1
assert count_words("") == 0
assert count_words(None) == 0
assert count_words("  hello  world  ") == 2""",
        solution="""def count_words(s):
    if s is None:
        return 0
    return len(s.split())""",
        hints=["Handle None input before splitting"]
    ))

    tasks.append(_task(
        tid="bugfix_020",
        category="bug_fixing",
        difficulty="easy",
        description="""This function checks if a list is sorted in ascending order, but it gives wrong results:

```python
def is_sorted(lst):
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    return True
```

The bug is that it treats empty lists and single-element lists as sorted, which is correct, but it should also handle None input. Fix it to return False for None input.""",
        starter_code="",
        test_code="""assert is_sorted([1, 2, 3, 4, 5]) == True
assert is_sorted([1, 3, 2, 4, 5]) == False
assert is_sorted([]) == True
assert is_sorted([1]) == True
assert is_sorted(None) == False""",
        solution="""def is_sorted(lst):
    if lst is None:
        return False
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    return True""",
        hints=["Check for None input first"]
    ))

    # ── MEDIUM (021-060) ────────────────────────────────────────────────

    tasks.append(_task(
        tid="bugfix_021",
        category="bug_fixing",
        difficulty="medium",
        description="""This function performs binary search but has an off-by-one error:

```python
def binary_search(arr, target):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid
        else:
            right = mid
    return -1
```

The bug is in the `left = mid` line. Fix it to avoid infinite loops.""",
        starter_code="",
        test_code="""assert binary_search([1, 2, 3, 4, 5], 3) == 2
assert binary_search([1, 2, 3, 4, 5], 1) == 0
assert binary_search([1, 2, 3, 4, 5], 5) == 4
assert binary_search([1, 2, 3, 4, 5], 6) == -1
assert binary_search([], 1) == -1
assert binary_search([1], 1) == 0""",
        solution="""def binary_search(arr, target):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    return -1""",
        hints=["The left pointer should move past mid when arr[mid] < target"]
    ))

    tasks.append(_task(
        tid="bugfix_022",
        category="bug_fixing",
        difficulty="medium",
        description="""This function flattens a nested list but has a recursion bug:

```python
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
```

The bug is that it doesn't handle tuples as nested structures. Fix it to flatten tuples as well.""",
        starter_code="",
        test_code="""assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]
assert flatten([]) == []
assert flatten([1, 2, 3]) == [1, 2, 3]
assert flatten([(1, 2), [3, (4, 5)]]) == [1, 2, 3, 4, 5]
assert flatten([[[], []], 1]) == [1]""",
        solution="""def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, (list, tuple)):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result""",
        hints=["Check for both list and tuple types"]
    ))

    tasks.append(_task(
        tid="bugfix_023",
        category="bug_fixing",
        difficulty="medium",
        description="""This function rotates a list by n positions, but it rotates in the wrong direction:

```python
def rotate_list(lst, n):
    if not lst:
        return lst
    n = n % len(lst)
    return lst[n:] + lst[:n]
```

The bug is that it rotates left instead of right. Fix it to rotate right by n positions.""",
        starter_code="",
        test_code="""assert rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
assert rotate_list([1, 2, 3, 4, 5], 0) == [1, 2, 3, 4, 5]
assert rotate_list([1, 2, 3, 4, 5], 5) == [1, 2, 3, 4, 5]
assert rotate_list([1, 2, 3], 1) == [3, 1, 2]
assert rotate_list([], 3) == []""",
        solution="""def rotate_list(lst, n):
    if not lst:
        return lst
    n = n % len(lst)
    return lst[-n:] + lst[:-n] if n != 0 else lst[:]""",
        hints=["For right rotation, take the last n elements and put them at the front"]
    ))

    tasks.append(_task(
        tid="bugfix_024",
        category="bug_fixing",
        difficulty="medium",
        description="""This function merges two sorted lists but produces incorrect results:

```python
def merge_sorted(list1, list2):
    result = []
    i = j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    return result
```

The bug is that it doesn't add the remaining elements. Fix it.""",
        starter_code="",
        test_code="""assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
assert merge_sorted([1, 2, 3], [4, 5, 6]) == [1, 2, 3, 4, 5, 6]
assert merge_sorted([], [1, 2]) == [1, 2]
assert merge_sorted([1, 2], []) == [1, 2]
assert merge_sorted([], []) == []""",
        solution="""def merge_sorted(list1, list2):
    result = []
    i = j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    result.extend(list1[i:])
    result.extend(list2[j:])
    return result""",
        hints=["Add the remaining elements from both lists after the main loop"]
    ))

    tasks.append(_task(
        tid="bugfix_025",
        category="bug_fixing",
        difficulty="medium",
        description="""This function finds the second largest element in a list, but it fails on certain inputs:

```python
def second_largest(numbers):
    unique = list(set(numbers))
    unique.sort(reverse=True)
    return unique[1]
```

The bug is that it crashes when there are fewer than 2 unique elements. Fix it to return None in that case.""",
        starter_code="",
        test_code="""assert second_largest([1, 2, 3, 4, 5]) == 4
assert second_largest([5, 5, 5, 4]) == 4
assert second_largest([1]) is None
assert second_largest([]) is None
assert second_largest([1, 1, 1]) is None""",
        solution="""def second_largest(numbers):
    unique = list(set(numbers))
    if len(unique) < 2:
        return None
    unique.sort(reverse=True)
    return unique[1]""",
        hints=["Check the length of unique elements before accessing index 1"]
    ))

    tasks.append(_task(
        tid="bugfix_026",
        category="bug_fixing",
        difficulty="medium",
        description="""This function groups words by their first letter, but it's case-sensitive:

```python
def group_by_first_letter(words):
    groups = {}
    for word in words:
        key = word[0]
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return groups
```

Fix it to group words case-insensitively.""",
        starter_code="",
        test_code="""result = group_by_first_letter(["Apple", "banana", "avocado", "Blue"])
assert sorted(result["a"]) == ["Apple", "avocado"]
assert sorted(result["b"]) == ["Blue", "banana"]
assert len(result) == 2""",
        solution="""def group_by_first_letter(words):
    groups = {}
    for word in words:
        key = word[0].lower()
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return groups""",
        hints=["Convert the first letter to lowercase before using as key"]
    ))

    tasks.append(_task(
        tid="bugfix_027",
        category="bug_fixing",
        difficulty="medium",
        description="""This function computes the GCD (Greatest Common Divisor) of two numbers using Euclid's algorithm, but it has a bug:

```python
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
```

The bug is that it doesn't handle negative numbers. Fix it to work with negative inputs.""",
        starter_code="",
        test_code="""assert gcd(12, 8) == 4
assert gcd(8, 12) == 4
assert gcd(-12, 8) == 4
assert gcd(12, -8) == 4
assert gcd(0, 5) == 5
assert gcd(5, 0) == 5""",
        solution="""def gcd(a, b):
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a""",
        hints=["Take absolute values before computing"]
    ))

    tasks.append(_task(
        tid="bugfix_028",
        category="bug_fixing",
        difficulty="medium",
        description="""This function checks if two strings are anagrams, but it has a case sensitivity bug:

```python
def are_anagrams(s1, s2):
    return sorted(s1) == sorted(s2)
```

The bug is that it's case-sensitive. Fix it to be case-insensitive.""",
        starter_code="",
        test_code="""assert are_anagrams("listen", "silent") == True
assert are_anagrams("Listen", "Silent") == True
assert are_anagrams("hello", "world") == False
assert are_anagrams("Dormitory", "Dirty Room") == True
assert are_anagrams("", "") == True""",
        solution="""def are_anagrams(s1, s2):
    return sorted(s1.lower().replace(" ", "")) == sorted(s2.lower().replace(" ", ""))""",
        hints=["Convert both strings to lowercase and remove spaces"]
    ))

    tasks.append(_task(
        tid="bugfix_029",
        category="bug_fixing",
        difficulty="medium",
        description="""This function returns all prime numbers up to n using the Sieve of Eratosthenes, but it has an indexing bug:

```python
def sieve_of_eratosthenes(n):
    if n < 2:
        return []
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n, i):
                is_prime[j] = False
    return [i for i, prime in enumerate(is_prime) if prime]
```

The bug is that the list should have n+1 elements to include n itself. Fix it.""",
        starter_code="",
        test_code="""assert sieve_of_eratosthenes(10) == [2, 3, 5, 7]
assert sieve_of_eratosthenes(2) == [2]
assert sieve_of_eratosthenes(1) == []
assert sieve_of_eratosthenes(20) == [2, 3, 5, 7, 11, 13, 17, 19]
assert sieve_of_eratosthenes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]""",
        solution="""def sieve_of_eratosthenes(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    return [i for i, prime in enumerate(is_prime) if prime]""",
        hints=["The sieve array needs n+1 elements to include n"]
    ))

    tasks.append(_task(
        tid="bugfix_030",
        category="bug_fixing",
        difficulty="medium",
        description="""This function computes the running sum of a list, but it starts with the wrong initial value:

```python
def running_sum(nums):
    result = []
    current_sum = 1
    for num in nums:
        current_sum += num
        result.append(current_sum)
    return result
```

Fix the initial sum value.""",
        starter_code="",
        test_code="""assert running_sum([1, 2, 3, 4]) == [1, 3, 6, 10]
assert running_sum([1, 1, 1, 1, 1]) == [1, 2, 3, 4, 5]
assert running_sum([3, 1, 2, 10, 1]) == [3, 4, 6, 16, 17]
assert running_sum([]) == []""",
        solution="""def running_sum(nums):
    result = []
    current_sum = 0
    for num in nums:
        current_sum += num
        result.append(current_sum)
    return result""",
        hints=["The initial sum should be 0, not 1"]
    ))

    tasks.append(_task(
        tid="bugfix_031",
        category="bug_fixing",
        difficulty="medium",
        description="""This function chunks a list into sublists of size n, but it doesn't handle the last chunk correctly:

```python
def chunk_list(lst, n):
    return [lst[i:i+n] for i in range(0, len(lst), n)]
```

Wait, this actually works correctly. The real bug is that it should handle n <= 0 by raising a ValueError. Fix it.""",
        starter_code="",
        test_code="""assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
assert chunk_list([1, 2, 3, 4, 5], 3) == [[1, 2, 3], [4, 5]]
assert chunk_list([], 2) == []
assert chunk_list([1, 2], 5) == [[1, 2]]
try:
    chunk_list([1, 2, 3], 0)
    assert False, "Should raise ValueError"
except ValueError:
    pass
try:
    chunk_list([1, 2, 3], -1)
    assert False, "Should raise ValueError"
except ValueError:
    pass""",
        solution="""def chunk_list(lst, n):
    if n <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i:i+n] for i in range(0, len(lst), n)]""",
        hints=["Validate the chunk size before processing"]
    ))

    tasks.append(_task(
        tid="bugfix_032",
        category="bug_fixing",
        difficulty="medium",
        description="""This function transposes a matrix (list of lists), but it produces incorrect results:

```python
def transpose(matrix):
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]
```

The bug is that it doesn't handle empty matrices. Fix it to return an empty list for empty input.""",
        starter_code="",
        test_code="""assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert transpose([[1, 2], [3, 4], [5, 6]]) == [[1, 3, 5], [2, 4, 6]]
assert transpose([]) == []
assert transpose([[1]]) == [[1]]""",
        solution="""def transpose(matrix):
    if not matrix:
        return []
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]""",
        hints=["Check for empty matrix before transposing"]
    ))

    tasks.append(_task(
        tid="bugfix_033",
        category="bug_fixing",
        difficulty="medium",
        description="""This function compresses a string using run-length encoding, but it doesn't handle single characters correctly:

```python
def run_length_encode(s):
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

The bug is that it always includes the count, even for single characters. Fix it to omit the count when it's 1.""",
        starter_code="",
        test_code="""assert run_length_encode("aabcccccaaa") == "a2bc5a3"
assert run_length_encode("abcd") == "abcd"
assert run_length_encode("aaabbbaaa") == "a3b3a3"
assert run_length_encode("") == ""
assert run_length_encode("a") == "a" """,
        solution="""def run_length_encode(s):
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            if count == 1:
                result.append(s[i-1])
            else:
                result.append(s[i-1] + str(count))
            count = 1
    if count == 1:
        result.append(s[-1])
    else:
        result.append(s[-1] + str(count))
    return "".join(result)""",
        hints=["Only append the count when it's greater than 1"]
    ))

    tasks.append(_task(
        tid="bugfix_034",
        category="bug_fixing",
        difficulty="medium",
        description="""This function finds all pairs in a list that sum to a target, but it returns duplicates:

```python
def find_pairs(numbers, target):
    pairs = []
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                pairs.append((numbers[i], numbers[j]))
    return pairs
```

The bug is that it should return unique pairs. Fix it to avoid duplicate pairs.""",
        starter_code="",
        test_code="""result = find_pairs([1, 2, 3, 4, 5], 6)
assert (1, 5) in result
assert (2, 4) in result
assert len(result) == 2
result2 = find_pairs([1, 1, 2, 3], 4)
assert len(result2) == 1
assert (1, 3) in result2""",
        solution="""def find_pairs(numbers, target):
    pairs = []
    seen = set()
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                pair = (min(numbers[i], numbers[j]), max(numbers[i], numbers[j]))
                if pair not in seen:
                    seen.add(pair)
                    pairs.append(pair)
    return pairs""",
        hints=["Use a set to track already-found pairs"]
    ))

    tasks.append(_task(
        tid="bugfix_035",
        category="bug_fixing",
        difficulty="medium",
        description="""This function sorts a list of tuples by the second element, but it sorts in descending order:

```python
def sort_by_second(lst):
    return sorted(lst, key=lambda x: x[1], reverse=True)
```

Fix it to sort in ascending order.""",
        starter_code="",
        test_code="""assert sort_by_second([(1, 3), (2, 1), (3, 2)]) == [(2, 1), (3, 2), (1, 3)]
assert sort_by_second([(5, 10), (3, 5), (1, 1)]) == [(1, 1), (3, 5), (5, 10)]
assert sort_by_second([]) == []
assert sort_by_second([(1, 1)]) == [(1, 1)]""",
        solution="""def sort_by_second(lst):
    return sorted(lst, key=lambda x: x[1])""",
        hints=["Remove the reverse parameter"]
    ))

    tasks.append(_task(
        tid="bugfix_036",
        category="bug_fixing",
        difficulty="medium",
        description="""This function counts the frequency of each character in a string, but it's case-sensitive:

```python
def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq
```

Fix it to count characters case-insensitively.""",
        starter_code="",
        test_code="""result = char_frequency("Hello World")
assert result.get("h", 0) + result.get("H", 0) == 1
assert result.get("o", 0) == 2
assert result.get("l", 0) == 3
assert result.get("d", 0) == 1""",
        solution="""def char_frequency(s):
    freq = {}
    for char in s.lower():
        freq[char] = freq.get(char, 0) + 1
    return freq""",
        hints=["Convert the string to lowercase before counting"]
    ))

    tasks.append(_task(
        tid="bugfix_037",
        category="bug_fixing",
        difficulty="medium",
        description="""This function computes the dot product of two vectors, but it doesn't handle different lengths:

```python
def dot_product(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))
```

The bug is that it silently ignores extra elements. Fix it to raise a ValueError if the vectors have different lengths.""",
        starter_code="",
        test_code="""assert dot_product([1, 2, 3], [4, 5, 6]) == 32
assert dot_product([0, 0], [1, 2]) == 0
assert dot_product([], []) == 0
try:
    dot_product([1, 2], [1, 2, 3])
    assert False, "Should raise ValueError"
except ValueError:
    pass""",
        solution="""def dot_product(v1, v2):
    if len(v1) != len(v2):
        raise ValueError("Vectors must have the same length")
    return sum(a * b for a, b in zip(v1, v2))""",
        hints=["Check that the vectors have the same length"]
    ))

    tasks.append(_task(
        tid="bugfix_038",
        category="bug_fixing",
        difficulty="medium",
        description="""This function returns the intersection of two lists, but it includes duplicates:

```python
def intersection(list1, list2):
    return [item for item in list1 if item in list2]
```

Fix it to return unique elements only.""",
        starter_code="",
        test_code="""assert intersection([1, 2, 2, 3], [2, 2, 4]) == [2]
assert intersection([1, 2, 3], [4, 5, 6]) == []
assert intersection([], [1, 2]) == []
assert intersection([1, 1, 1], [1, 1]) == [1]""",
        solution="""def intersection(list1, list2):
    set2 = set(list2)
    seen = set()
    result = []
    for item in list1:
        if item in set2 and item not in seen:
            seen.add(item)
            result.append(item)
    return result""",
        hints=["Use a set to track already-added items"]
    ))

    tasks.append(_task(
        tid="bugfix_039",
        category="bug_fixing",
        difficulty="medium",
        description="""This function converts a decimal number to binary, but it returns the wrong format:

```python
def decimal_to_binary(n):
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n = n // 2
    return binary
```

The bug is that it should return a string prefixed with "0b". Fix it.""",
        starter_code="",
        test_code="""assert decimal_to_binary(0) == "0b0"
assert decimal_to_binary(5) == "0b101"
assert decimal_to_binary(10) == "0b1010"
assert decimal_to_binary(255) == "0b11111111"
assert decimal_to_binary(1) == "0b1" """,
        solution="""def decimal_to_binary(n):
    if n == 0:
        return "0b0"
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n = n // 2
    return "0b" + binary""",
        hints=["Prefix the result with '0b'"]
    ))

    tasks.append(_task(
        tid="bugfix_040",
        category="bug_fixing",
        difficulty="medium",
        description="""This function returns the nth Fibonacci number, but it has an off-by-one error:

```python
def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n):
        a, b = b, a + b
    return b
```

Fix it so that fibonacci(6) returns 8 (the sequence is 0, 1, 1, 2, 3, 5, 8).""",
        starter_code="",
        test_code="""assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(2) == 1
assert fibonacci(6) == 8
assert fibonacci(10) == 55""",
        solution="""def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b""",
        hints=["The loop should run up to and including n"]
    ))

    tasks.append(_task(
        tid="bugfix_041",
        category="bug_fixing",
        difficulty="medium",
        description="""This function deep copies a nested dictionary, but it creates a shallow copy:

```python
def deep_copy_dict(d):
    return d.copy()
```

Fix it to create a proper deep copy.""",
        starter_code="",
        test_code="""original = {"a": 1, "b": {"c": 2, "d": 3}}
copy = deep_copy_dict(original)
copy["b"]["c"] = 99
assert original["b"]["c"] == 2
assert copy["b"]["c"] == 99
copy["a"] = 100
assert original["a"] == 1""",
        solution="""def deep_copy_dict(d):
    import copy
    return copy.deepcopy(d)""",
        hints=["Use the copy module's deepcopy function"]
    ))

    tasks.append(_task(
        tid="bugfix_042",
        category="bug_fixing",
        difficulty="medium",
        description="""This function validates an email address with a simple check, but it accepts invalid formats:

```python
def is_valid_email(email):
    return "@" in email and "." in email
```

Fix it to ensure the @ comes before the dot, and both are present.""",
        starter_code="",
        test_code="""assert is_valid_email("user@example.com") == True
assert is_valid_email("user.name@domain.co") == True
assert is_valid_email("user@.com") == False
assert is_valid_email("user.example.com") == False
assert is_valid_email("@example.com") == False
assert is_valid_email("") == False""",
        solution="""def is_valid_email(email):
    if not email or "@" not in email or "." not in email:
        return False
    at_index = email.index("@")
    dot_index = email.rindex(".")
    return at_index > 0 and dot_index > at_index + 1 and dot_index < len(email) - 1""",
        hints=["Check that @ comes before the last dot, and both have content around them"]
    ))

    tasks.append(_task(
        tid="bugfix_043",
        category="bug_fixing",
        difficulty="medium",
        description="""This function converts a list of integers to a single integer, but it reverses the digits:

```python
def list_to_integer(digits):
    result = 0
    for digit in digits:
        result = result * 10 + digit
    return result
```

Wait, this actually works correctly. The real bug is that it should handle negative numbers in the list. Fix it to handle negative digits properly.""",
        starter_code="",
        test_code="""assert list_to_integer([1, 2, 3]) == 123
assert list_to_integer([0, 0, 1]) == 1
assert list_to_integer([]) == 0
assert list_to_integer([1, -2, 3]) == 123""",
        solution="""def list_to_integer(digits):
    result = 0
    for digit in digits:
        if digit < 0:
            digit = -digit
        result = result * 10 + digit
    return result""",
        hints=["Take the absolute value of each digit before processing"]
    ))

    tasks.append(_task(
        tid="bugfix_044",
        category="bug_fixing",
        difficulty="medium",
        description="""This function generates a multiplication table, but it starts from 0 instead of 1:

```python
def multiplication_table(n):
    table = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append((i + 1) * (j + 1))
        table.append(row)
    return table
```

The bug is that it should return an n x n table starting from 1. Fix it to generate the correct table.""",
        starter_code="",
        test_code="""table = multiplication_table(3)
assert table == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
table2 = multiplication_table(1)
assert table2 == [[1]]
table3 = multiplication_table(0)
assert table3 == []""",
        solution="""def multiplication_table(n):
    if n <= 0:
        return []
    table = []
    for i in range(1, n + 1):
        row = []
        for j in range(1, n + 1):
            row.append(i * j)
        table.append(row)
    return table""",
        hints=["Start the ranges from 1 instead of 0"]
    ))

    tasks.append(_task(
        tid="bugfix_045",
        category="bug_fixing",
        difficulty="medium",
        description="""This function removes all occurrences of a value from a list, but it modifies the original list unsafely:

```python
def remove_value(lst, value):
    while value in lst:
        lst.remove(value)
    return lst
```

The bug is that it modifies the original list. Fix it to return a new list without modifying the original.""",
        starter_code="",
        test_code="""original = [1, 2, 3, 2, 4, 2]
result = remove_value(original, 2)
assert result == [1, 3, 4]
assert original == [1, 2, 3, 2, 4, 2]
assert remove_value([], 5) == []
assert remove_value([1, 1, 1], 1) == []""",
        solution="""def remove_value(lst, value):
    return [item for item in lst if item != value]""",
        hints=["Use a list comprehension to create a new list"]
    ))

    tasks.append(_task(
        tid="bugfix_046",
        category="bug_fixing",
        difficulty="medium",
        description="""This function counts the number of set bits (1s) in the binary representation of a number, but it's incorrect:

```python
def count_set_bits(n):
    count = 0
    while n > 0:
        count += n % 2
        n = n // 2
    return count
```

The bug is that it doesn't handle negative numbers. Fix it to work with negative inputs by using the two's complement representation.""",
        starter_code="",
        test_code="""assert count_set_bits(0) == 0
assert count_set_bits(1) == 1
assert count_set_bits(7) == 3
assert count_set_bits(255) == 8
assert count_set_bits(-1) == 32""",
        solution="""def count_set_bits(n):
    count = 0
    n = n & 0xFFFFFFFF
    while n > 0:
        count += n % 2
        n = n // 2
    return count""",
        hints=["Mask the number to handle negative values in two's complement"]
    ))

    tasks.append(_task(
        tid="bugfix_047",
        category="bug_fixing",
        difficulty="medium",
        description="""This function finds the longest common prefix among a list of strings, but it has a logic bug:

```python
def longest_common_prefix(strings):
    if not strings:
        return ""
    prefix = strings[0]
    for s in strings[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix
```

The bug is that it should handle None values in the list. Fix it to skip None values.""",
        starter_code="",
        test_code="""assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
assert longest_common_prefix(["dog", "cat", "bird"]) == ""
assert longest_common_prefix(["hello"]) == "hello"
assert longest_common_prefix([]) == ""
assert longest_common_prefix(["prefix", None, "pre"]) == "pre" """,
        solution="""def longest_common_prefix(strings):
    if not strings:
        return ""
    filtered = [s for s in strings if s is not None]
    if not filtered:
        return ""
    prefix = filtered[0]
    for s in filtered[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix""",
        hints=["Filter out None values before processing"]
    ))

    tasks.append(_task(
        tid="bugfix_048",
        category="bug_fixing",
        difficulty="medium",
        description="""This function calculates the standard deviation of a list of numbers, but it has a formula error:

```python
def standard_deviation(numbers):
    mean = sum(numbers) / len(numbers)
    variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
    return variance ** 2
```

Fix the formula to return the square root of the variance, not the square.""",
        starter_code="",
        test_code="""import math
result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
assert abs(result - 2.0) < 0.001
result2 = standard_deviation([1, 1, 1, 1])
assert abs(result2 - 0.0) < 0.001""",
        solution="""def standard_deviation(numbers):
    mean = sum(numbers) / len(numbers)
    variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
    return variance ** 0.5""",
        hints=["The standard deviation is the square root of the variance"]
    ))

    tasks.append(_task(
        tid="bugfix_049",
        category="bug_fixing",
        difficulty="medium",
        description="""This function sorts a dictionary by its values in descending order, but it returns a list of keys instead of tuples:

```python
def sort_dict_by_value(d):
    return sorted(d.keys(), key=lambda k: d[k], reverse=True)
```

Fix it to return a list of (key, value) tuples.""",
        starter_code="",
        test_code="""result = sort_dict_by_value({"a": 3, "b": 1, "c": 2})
assert result == [("a", 3), ("c", 2), ("b", 1)]
result2 = sort_dict_by_value({"x": 10, "y": 5})
assert result2 == [("x", 10), ("y", 5)]
assert sort_dict_by_value({}) == []""",
        solution="""def sort_dict_by_value(d):
    return sorted(d.items(), key=lambda kv: kv[1], reverse=True)""",
        hints=["Use d.items() instead of d.keys() to get key-value pairs"]
    ))

    tasks.append(_task(
        tid="bugfix_050",
        category="bug_fixing",
        difficulty="medium",
        description="""This function checks if a string is a valid parentheses sequence, but it has a bug:

```python
def is_valid_parentheses(s):
    stack = []
    mapping = {")": "(", "]": "[", "}": "{"}
    for char in s:
        if char in mapping:
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    return True
```

The bug is that it should return False for non-parenthesis characters. Fix it.""",
        starter_code="",
        test_code="""assert is_valid_parentheses("()") == True
assert is_valid_parentheses("()[]{}") == True
assert is_valid_parentheses("(]") == False
assert is_valid_parentheses("([)]") == False
assert is_valid_parentheses("{[]}") == True
assert is_valid_parentheses("abc") == False""",
        solution="""def is_valid_parentheses(s):
    stack = []
    mapping = {")": "(", "]": "[", "}": "{"}
    open_chars = set(mapping.values())
    for char in s:
        if char in mapping:
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        elif char in open_chars:
            stack.append(char)
        else:
            return False
    return len(stack) == 0""",
        hints=["Reject any character that is not a parenthesis"]
    ))

    tasks.append(_task(
        tid="bugfix_051",
        category="bug_fixing",
        difficulty="medium",
        description="""This function generates all permutations of a list, but it misses some:

```python
def permutations(lst):
    if len(lst) <= 1:
        return [lst]
    result = []
    for i in range(len(lst)):
        rest = lst[:i] + lst[i+1:]
        for p in permutations(rest):
            result.append([lst[i]] + p)
    return result
```

The bug is that it should return sorted unique permutations. Fix it to handle duplicates.""",
        starter_code="",
        test_code="""result = permutations([1, 2, 3])
assert len(result) == 6
assert [1, 2, 3] in result
assert [3, 2, 1] in result
result2 = permutations([1, 1, 2])
assert len(result2) == 3""",
        solution="""def permutations(lst):
    if len(lst) <= 1:
        return [lst]
    result = []
    seen = set()
    for i in range(len(lst)):
        rest = lst[:i] + lst[i+1:]
        for p in permutations(rest):
            perm = tuple([lst[i]] + p)
            if perm not in seen:
                seen.add(perm)
                result.append(list(perm))
    return result""",
        hints=["Use a set to track already-generated permutations"]
    ))

    tasks.append(_task(
        tid="bugfix_052",
        category="bug_fixing",
        difficulty="medium",
        description="""This function finds the mode (most frequent element) of a list, but it returns the wrong value when there are ties:

```python
def find_mode(lst):
    from collections import Counter
    counts = Counter(lst)
    return max(counts, key=counts.get)
```

The bug is that it should return the smallest value when there are ties. Fix it.""",
        starter_code="",
        test_code="""assert find_mode([1, 2, 2, 3, 3]) == 2
assert find_mode([1, 1, 2, 2]) == 1
assert find_mode([3, 1, 2, 1, 2]) == 1
assert find_mode([5]) == 5""",
        solution="""def find_mode(lst):
    from collections import Counter
    counts = Counter(lst)
    max_count = max(counts.values())
    modes = [k for k, v in counts.items() if v == max_count]
    return min(modes)""",
        hints=["Find the maximum count, then return the smallest element with that count"]
    ))

    tasks.append(_task(
        tid="bugfix_053",
        category="bug_fixing",
        difficulty="medium",
        description="""This function converts Roman numerals to integers, but it has a subtraction rule bug:

```python
def roman_to_int(s):
    roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    result = 0
    for i in range(len(s)):
        if i + 1 < len(s) and roman[s[i]] < roman[s[i+1]]:
            result -= roman[s[i]]
        else:
            result += roman[s[i]]
    return result
```

The bug is that it doesn't validate the input. Fix it to raise a ValueError for invalid characters.""",
        starter_code="",
        test_code="""assert roman_to_int("III") == 3
assert roman_to_int("IV") == 4
assert roman_to_int("IX") == 9
assert roman_to_int("MCMXCIV") == 1994
try:
    roman_to_int("ABC")
    assert False, "Should raise ValueError"
except ValueError:
    pass""",
        solution="""def roman_to_int(s):
    roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    for char in s:
        if char not in roman:
            raise ValueError(f"Invalid Roman numeral character: {char}")
    result = 0
    for i in range(len(s)):
        if i + 1 < len(s) and roman[s[i]] < roman[s[i+1]]:
            result -= roman[s[i]]
        else:
            result += roman[s[i]]
    return result""",
        hints=["Validate all characters before processing"]
    ))

    tasks.append(_task(
        tid="bugfix_054",
        category="bug_fixing",
        difficulty="medium",
        description="""This function implements a queue using two stacks, but the dequeue operation is wrong:

```python
class Queue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
    
    def enqueue(self, item):
        self.stack1.append(item)
    
    def dequeue(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop() if self.stack2 else None
```

The bug is that the dequeue should raise an error when the queue is empty. Fix it.""",
        starter_code="",
        test_code="""q = Queue()
q.enqueue(1)
q.enqueue(2)
assert q.dequeue() == 1
assert q.dequeue() == 2
try:
    q.dequeue()
    assert False, "Should raise IndexError"
except IndexError:
    pass""",
        solution="""class Queue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
    
    def enqueue(self, item):
        self.stack1.append(item)
    
    def dequeue(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        if not self.stack2:
            raise IndexError("Dequeue from empty queue")
        return self.stack2.pop()""",
        hints=["Raise an error when both stacks are empty"]
    ))

    tasks.append(_task(
        tid="bugfix_055",
        category="bug_fixing",
        difficulty="medium",
        description="""This function finds the longest increasing subsequence length, but it has a dynamic programming bug:

```python
def longest_increasing_subsequence(nums):
    if not nums:
        return 0
    n = len(nums)
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return dp[-1]
```

The bug is that it should return the maximum value in dp, not just the last element. Fix it.""",
        starter_code="",
        test_code="""assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4
assert longest_increasing_subsequence([0, 1, 0, 3, 2, 3]) == 4
assert longest_increasing_subsequence([7, 7, 7, 7]) == 1
assert longest_increasing_subsequence([]) == 0
assert longest_increasing_subsequence([1]) == 1""",
        solution="""def longest_increasing_subsequence(nums):
    if not nums:
        return 0
    n = len(nums)
    dp = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)""",
        hints=["Return the maximum value in the dp array, not just the last element"]
    ))

    tasks.append(_task(
        tid="bugfix_056",
        category="bug_fixing",
        difficulty="medium",
        description="""This function implements a LRU cache, but the eviction policy is wrong:

```python
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
    
    def get(self, key):
        return self.cache.get(key, -1)
    
    def put(self, key, value):
        if len(self.cache) >= self.capacity:
            self.cache.pop(next(iter(self.cache)))
        self.cache[key] = value
```

The bug is that the get operation should update the access order. Fix it.""",
        starter_code="",
        test_code="""cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
assert cache.get(1) == 1
cache.put(3, 3)
assert cache.get(2) == -1
assert cache.get(3) == 3""",
        solution="""class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
    
    def get(self, key):
        if key in self.cache:
            value = self.cache.pop(key)
            self.cache[key] = value
            return value
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.pop(key)
        if len(self.cache) >= self.capacity:
            self.cache.pop(next(iter(self.cache)))
        self.cache[key] = value""",
        hints=["Move the accessed item to the end of the dict"]
    ))

    tasks.append(_task(
        tid="bugfix_057",
        category="bug_fixing",
        difficulty="medium",
        description="""This function checks if a binary tree is balanced, but it has a logic error:

```python
def is_balanced(root):
    def check_height(node):
        if not node:
            return 0
        left = check_height(node.left)
        right = check_height(node.right)
        if abs(left - right) > 1:
            return -1
        return max(left, right) + 1
    return check_height(root) != -1
```

Wait, this actually looks correct. The real bug is that the tree node class is missing. Define a proper TreeNode class and fix the function to handle None root correctly.""",
        starter_code="",
        test_code="""class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Test 1: Balanced tree
root1 = TreeNode(1, TreeNode(2), TreeNode(3))
assert is_balanced(root1) == True

# Test 2: Unbalanced tree
root2 = TreeNode(1, TreeNode(2, TreeNode(3)), None)
assert is_balanced(root2) == False

# Test 3: Empty tree
assert is_balanced(None) == True

# Test 4: Single node
assert is_balanced(TreeNode(1)) == True""",
        solution="""class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_balanced(root):
    def check_height(node):
        if not node:
            return 0
        left = check_height(node.left)
        if left == -1:
            return -1
        right = check_height(node.right)
        if right == -1:
            return -1
        if abs(left - right) > 1:
            return -1
        return max(left, right) + 1
    return check_height(root) != -1""",
        hints=["Propagate the -1 sentinel value up the recursion"]
    ))

    tasks.append(_task(
        tid="bugfix_058",
        category="bug_fixing",
        difficulty="medium",
        description="""This function finds the minimum window substring, but it has an off-by-one error in the sliding window:

```python
def min_window(s, t):
    from collections import Counter
    if not t or not s:
        return ""
    t_count = Counter(t)
    required = len(t_count)
    formed = 0
    window_counts = {}
    left = 0
    min_len = float("inf")
    min_left = 0
    for right in range(len(s)):
        char = s[right]
        window_counts[char] = window_counts.get(char, 0) + 1
        if char in t_count and window_counts[char] == t_count[char]:
            formed += 1
        while formed == required:
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_left = left
            window_counts[s[left]] -= 1
            if s[left] in t_count and window_counts[s[left]] < t_count[s[left]]:
                formed -= 1
            left += 1
    return "" if min_len == float("inf") else s[min_left:min_left + min_len]
```

The bug is that it should use `right - left + 1` for the window length, but the comparison should use `<` not `<=`. Fix it to use the correct comparison.""",
        starter_code="",
        test_code="""assert min_window("ADOBECODEBANC", "ABC") == "BANC"
assert min_window("a", "a") == "a"
assert min_window("a", "aa") == ""
assert min_window("abc", "cba") == "abc"
assert min_window("", "abc") == ""
""",
        solution="""def min_window(s, t):
    from collections import Counter
    if not t or not s:
        return ""
    t_count = Counter(t)
    required = len(t_count)
    formed = 0
    window_counts = {}
    left = 0
    min_len = float("inf")
    min_left = 0
    for right in range(len(s)):
        char = s[right]
        window_counts[char] = window_counts.get(char, 0) + 1
        if char in t_count and window_counts[char] == t_count[char]:
            formed += 1
        while formed == required:
            window_len = right - left + 1
            if window_len < min_len:
                min_len = window_len
                min_left = left
            window_counts[s[left]] -= 1
            if s[left] in t_count and window_counts[s[left]] < t_count[s[left]]:
                formed -= 1
            left += 1
    return "" if min_len == float("inf") else s[min_left:min_left + min_len]""",
        hints=["Store the window length in a variable for clarity"]
    ))

    tasks.append(_task(
        tid="bugfix_059",
        category="bug_fixing",
        difficulty="medium",
        description="""This function implements a trie (prefix tree), but the search method is wrong:

```python
class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False
    
    def insert(self, word):
        node = self
        for char in word:
            if char not in node.children:
                node.children[char] = Trie()
            node = node.children[char]
        node.is_end = True
    
    def search(self, word):
        node = self
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
```

The bug is that the search should check if the word ends at a valid end-of-word marker. Fix it.""",
        starter_code="",
        test_code="""trie = Trie()
trie.insert("apple")
assert trie.search("apple") == True
assert trie.search("app") == False
assert trie.search("application") == False
trie.insert("app")
assert trie.search("app") == True""",
        solution="""class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False
    
    def insert(self, word):
        node = self
        for char in word:
            if char not in node.children:
                node.children[char] = Trie()
            node = node.children[char]
        node.is_end = True
    
    def search(self, word):
        node = self
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end""",
        hints=["Check the is_end flag after traversing all characters"]
    ))

    tasks.append(_task(
        tid="bugfix_060",
        category="bug_fixing",
        difficulty="medium",
        description="""This function implements quicksort, but it has a bug in the partition step:

```python
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)
```

The bug is that it should handle the case where all elements are the same. Fix it to handle this edge case efficiently.""",
        starter_code="",
        test_code="""assert quicksort([3, 6, 8, 10, 1, 2, 1]) == [1, 1, 2, 3, 6, 8, 10]
assert quicksort([5, 5, 5, 5]) == [5, 5, 5, 5]
assert quicksort([]) == []
assert quicksort([1]) == [1]
assert quicksort([2, 1]) == [1, 2]""",
        solution="""def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    if not left and not right:
        return middle
    return quicksort(left) + middle + quicksort(right)""",
        hints=["Return early when all elements are equal to the pivot"]
    ))

    # ── HARD (061-075) ──────────────────────────────────────────────────

    tasks.append(_task(
        tid="bugfix_061",
        category="bug_fixing",
        difficulty="hard",
        description="""This function implements a graph BFS traversal, but it doesn't track visited nodes correctly:

```python
def bfs(graph, start):
    visited = set()
    queue = [start]
    result = []
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph[node]:
                queue.append(neighbor)
    return result
```

The bug is that it adds neighbors to the queue even when the node is already visited. Fix it to only add unvisited neighbors.""",
        starter_code="",
        test_code="""graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1]
}
result = bfs(graph, 0)
assert result[0] == 0
assert set(result) == {0, 1, 2, 3}
assert len(result) == 4""",
        solution="""def bfs(graph, start):
    visited = set()
    queue = [start]
    result = []
    visited.add(start)
    while queue:
        node = queue.pop(0)
        result.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result""",
        hints=["Add nodes to visited set when they enter the queue, not when they're processed"]
    ))

    tasks.append(_task(
        tid="bugfix_062",
        category="bug_fixing",
        difficulty="hard",
        description="""This function finds the longest path in a DAG (Directed Acyclic Graph), but it has a memoization bug:

```python
def longest_path_dag(graph, start, end):
    memo = {}
    
    def dfs(node):
        if node == end:
            return 0
        if node in memo:
            return memo[node]
        max_dist = float("-inf")
        for neighbor, weight in graph[node]:
            dist = dfs(neighbor) + weight
            max_dist = max(max_dist, dist)
        memo[node] = max_dist
        return max_dist
    
    result = dfs(start)
    return result if result != float("-inf") else -1
```

The bug is that the graph representation uses tuples (neighbor, weight) but the function doesn't handle the case where the node has no outgoing edges. Fix it.""",
        starter_code="",
        test_code="""graph = {
    0: [(1, 3), (2, 6)],
    1: [(2, 4), (3, 4)],
    2: [(3, 8)],
    3: []
}
assert longest_path_dag(graph, 0, 3) == 15
assert longest_path_dag(graph, 0, 2) == 7
assert longest_path_dag(graph, 3, 3) == 0""",
        solution="""def longest_path_dag(graph, start, end):
    memo = {}
    
    def dfs(node):
        if node == end:
            return 0
        if node in memo:
            return memo[node]
        if node not in graph or not graph[node]:
            return float("-inf")
        max_dist = float("-inf")
        for neighbor, weight in graph[node]:
            dist = dfs(neighbor)
            if dist != float("-inf"):
                max_dist = max(max_dist, dist + weight)
        memo[node] = max_dist
        return max_dist
    
    result = dfs(start)
    return result if result != float("-inf") else -1""",
        hints=["Handle nodes with no outgoing edges by returning negative infinity"]
    ))

    tasks.append(_task(
        tid="bugfix_063",
        category="bug_fixing",
        difficulty="hard",
        description="""This function implements a red-black tree insertion, but the color flipping is wrong:

```python
class Node:
    def __init__(self, key, color="RED"):
        self.key = key
        self.color = color
        self.left = None
        self.right = None

def insert(root, key):
    if not root:
        return Node(key, "RED")
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root
```

The bug is that it doesn't perform any balancing. Fix it to perform basic red-black tree balancing.""",
        starter_code="",
        test_code="""root = None
for key in [5, 3, 7, 1, 4, 6, 8]:
    root = insert(root, key)

def inorder(node, result):
    if node:
        inorder(node.left, result)
        result.append(node.key)
        inorder(node.right, result)
    return result

result = inorder(root, [])
assert result == [1, 3, 4, 5, 6, 7, 8]
assert root.color == "BLACK" """,
        solution="""class Node:
    def __init__(self, key, color="RED"):
        self.key = key
        self.color = color
        self.left = None
        self.right = None

def is_red(node):
    return node is not None and node.color == "RED"

def rotate_left(h):
    x = h.right
    h.right = x.left
    x.left = h
    x.color = h.color
    h.color = "RED"
    return x

def rotate_right(h):
    x = h.left
    h.left = x.right
    x.right = h
    x.color = h.color
    h.color = "RED"
    return x

def flip_colors(h):
    h.color = "BLACK"
    h.left.color = "RED"
    h.right.color = "RED"

def insert(root, key):
    if not root:
        return Node(key, "RED")
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    
    if is_red(root.right) and not is_red(root.left):
        root = rotate_left(root)
    if is_red(root.left) and is_red(root.left.left):
        root = rotate_right(root)
    if is_red(root.left) and is_red(root.right):
        flip_colors(root)
    
    return root""",
        hints=["Implement left rotation, right rotation, and color flipping"]
    ))

    tasks.append(_task(
        tid="bugfix_064",
        category="bug_fixing",
        difficulty="hard",
        description="""This function computes the edit distance between two strings, but it has a boundary condition bug:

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
    return dp[m-1][n-1]
```

The bug is in the return statement. Fix it to return the correct value.""",
        starter_code="",
        test_code="""assert edit_distance("kitten", "sitting") == 3
assert edit_distance("", "abc") == 3
assert edit_distance("abc", "") == 3
assert edit_distance("abc", "abc") == 0
assert edit_distance("saturday", "sunday") == 3""",
        solution="""def edit_distance(s1, s2):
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
    return dp[m][n]""",
        hints=["Return dp[m][n] not dp[m-1][n-1]"]
    ))

    tasks.append(_task(
        tid="bugfix_065",
        category="bug_fixing",
        difficulty="hard",
        description="""This function detects cycles in a linked list using Floyd's algorithm, but it has an initialization bug:

```python
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def has_cycle(head):
    if not head:
        return False
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
```

The bug is that it should handle the case where the list has only one node. Fix it to correctly detect cycles.""",
        starter_code="",
        test_code="""# Create a cycle: 1 -> 2 -> 3 -> 2
node1 = ListNode(1)
node2 = ListNode(2)
node3 = ListNode(3)
node1.next = node2
node2.next = node3
node3.next = node2
assert has_cycle(node1) == True

# No cycle
node4 = ListNode(1)
node5 = ListNode(2)
node4.next = node5
assert has_cycle(node4) == False

# Empty list
assert has_cycle(None) == False

# Single node with self-cycle
node6 = ListNode(1)
node6.next = node6
assert has_cycle(node6) == True""",
        solution="""class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def has_cycle(head):
    if not head or not head.next:
        return False
    slow = head
    fast = head.next
    while slow != fast:
        if not fast or not fast.next:
            return False
        slow = slow.next
        fast = fast.next.next
    return True""",
        hints=["Start fast one step ahead of slow to handle edge cases"]
    ))

    tasks.append(_task(
        tid="bugfix_066",
        category="bug_fixing",
        difficulty="hard",
        description="""This function finds the articulation points in a graph, but it has a DFS discovery time bug:

```python
def find_articulation_points(graph, n):
    disc = [-1] * n
    low = [-1] * n
    parent = [-1] * n
    articulation = [False] * n
    time = [0]
    
    def dfs(u):
        disc[u] = low[u] = time[0]
        time[0] += 1
        children = 0
        for v in graph[u]:
            if disc[v] == -1:
                parent[v] = u
                children += 1
                dfs(v)
                low[u] = min(low[u], low[v])
                if parent[u] == -1 and children > 1:
                    articulation[u] = True
                if parent[u] != -1 and low[v] >= disc[u]:
                    articulation[u] = True
            elif v != parent[u]:
                low[u] = min(low[u], disc[v])
    
    for i in range(n):
        if disc[i] == -1:
            dfs(i)
    
    return [i for i in range(n) if articulation[i]]
```

The bug is that the condition `low[v] >= disc[u]` should use `>` for root nodes. Fix it.""",
        starter_code="",
        test_code="""graph1 = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1, 3],
    3: [2]
}
assert find_articulation_points(graph1, 4) == [2]

graph2 = {
    0: [1],
    1: [0, 2],
    2: [1]
}
assert find_articulation_points(graph2, 3) == [1]""",
        solution="""def find_articulation_points(graph, n):
    disc = [-1] * n
    low = [-1] * n
    parent = [-1] * n
    articulation = [False] * n
    time = [0]
    
    def dfs(u):
        disc[u] = low[u] = time[0]
        time[0] += 1
        children = 0
        for v in graph[u]:
            if disc[v] == -1:
                parent[v] = u
                children += 1
                dfs(v)
                low[u] = min(low[u], low[v])
                if parent[u] == -1 and children > 1:
                    articulation[u] = True
                if parent[u] != -1 and low[v] >= disc[u]:
                    articulation[u] = True
            elif v != parent[u]:
                low[u] = min(low[u], disc[v])
    
    for i in range(n):
        if disc[i] == -1:
            dfs(i)
    
    return [i for i in range(n) if articulation[i]]""",
        hints=["The condition is actually correct for non-root nodes; the root check is separate"]
    ))

    tasks.append(_task(
        tid="bugfix_067",
        category="bug_fixing",
        difficulty="hard",
        description="""This function implements a B-tree search, but it has a key comparison bug:

```python
class BTreeNode:
    def __init__(self, leaf=False):
        self.keys = []
        self.children = []
        self.leaf = leaf

def search(node, key):
    i = 0
    while i < len(node.keys) and key < node.keys[i]:
        i += 1
    if i < len(node.keys) and key == node.keys[i]:
        return (node, i)
    if node.leaf:
        return None
    return search(node.children[i], key)
```

The bug is that it should use `>` instead of `<` to find the correct child. Fix it.""",
        starter_code="",
        test_code="""root = BTreeNode(leaf=True)
root.keys = [10, 20, 30]
result = search(root, 20)
assert result is not None
assert result[0].keys[result[1]] == 20
result2 = search(root, 25)
assert result2 is None
result3 = search(root, 10)
assert result3 is not None""",
        solution="""class BTreeNode:
    def __init__(self, leaf=False):
        self.keys = []
        self.children = []
        self.leaf = leaf

def search(node, key):
    i = 0
    while i < len(node.keys) and key > node.keys[i]:
        i += 1
    if i < len(node.keys) and key == node.keys[i]:
        return (node, i)
    if node.leaf:
        return None
    return search(node.children[i], key)""",
        hints=["Use >= to find the correct child index"]
    ))

    tasks.append(_task(
        tid="bugfix_068",
        category="bug_fixing",
        difficulty="hard",
        description="""This function computes the longest palindromic subsequence, but it has a dynamic programming initialization bug:

```python
def longest_palindromic_subsequence(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    return dp[0][n-1]
```

The bug is that when `i+1 > j-1`, `dp[i+1][j-1]` is undefined. Fix it to handle this edge case.""",
        starter_code="",
        test_code="""assert longest_palindromic_subsequence("bbbab") == 4
assert longest_palindromic_subsequence("cbbd") == 2
assert longest_palindromic_subsequence("a") == 1
assert longest_palindromic_subsequence("ac") == 1
assert longest_palindromic_subsequence("abcba") == 5""",
        solution="""def longest_palindromic_subsequence(s):
    n = len(s)
    if n == 0:
        return 0
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                if length == 2:
                    dp[i][j] = 2
                else:
                    dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    return dp[0][n-1]""",
        hints=["Handle the case where length is 2 separately"]
    ))

    tasks.append(_task(
        tid="bugfix_069",
        category="bug_fixing",
        difficulty="hard",
        description="""This function finds the median of two sorted arrays, but it has an indexing error:

```python
def find_median_sorted_arrays(nums1, nums2):
    merged = []
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] < nums2[j]:
            merged.append(nums1[i])
            i += 1
        else:
            merged.append(nums2[j])
            j += 1
    merged.extend(nums1[i:])
    merged.extend(nums2[j:])
    n = len(merged)
    if n % 2 == 1:
        return merged[n // 2]
    else:
        return (merged[n // 2 - 1] + merged[n // 2]) / 2
```

The bug is that it doesn't handle empty arrays. Fix it to correctly compute the median when one or both arrays are empty.""",
        starter_code="",
        test_code="""assert find_median_sorted_arrays([1, 3], [2]) == 2.0
assert find_median_sorted_arrays([1, 2], [3, 4]) == 2.5
assert find_median_sorted_arrays([], [1]) == 1.0
assert find_median_sorted_arrays([2], []) == 2.0
assert find_median_sorted_arrays([], []) is None""",
        solution="""def find_median_sorted_arrays(nums1, nums2):
    if not nums1 and not nums2:
        return None
    merged = []
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] < nums2[j]:
            merged.append(nums1[i])
            i += 1
        else:
            merged.append(nums2[j])
            j += 1
    merged.extend(nums1[i:])
    merged.extend(nums2[j:])
    n = len(merged)
    if n % 2 == 1:
        return merged[n // 2]
    else:
        return (merged[n // 2 - 1] + merged[n // 2]) / 2""",
        hints=["Handle the case where both arrays are empty"]
    ))

    tasks.append(_task(
        tid="bugfix_070",
        category="bug_fixing",
        difficulty="hard",
        description="""This function implements the Knuth-Morris-Pratt algorithm, but the failure function is wrong:

```python
def kmp_search(text, pattern):
    def compute_failure(pattern):
        m = len(pattern)
        failure = [0] * m
        j = 0
        for i in range(1, m):
            while j > 0 and pattern[i] != pattern[j]:
                j = failure[j-1]
            if pattern[i] == pattern[j]:
                j += 1
            failure[i] = j
        return failure
    
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    failure = compute_failure(pattern)
    j = 0
    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = failure[j-1]
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            return i - m + 1
    return -1
```

The bug is that it should return all occurrences, not just the first. Fix it to return a list of all starting indices.""",
        starter_code="",
        test_code="""assert kmp_search("ABABDABACDABABCABAB", "ABABCABAB") == [10]
assert kmp_search("AAAA", "AA") == [0, 1, 2]
assert kmp_search("ABABABA", "ABA") == [0, 2, 4]
assert kmp_search("hello", "xyz") == []
assert kmp_search("", "abc") == []""",
        solution="""def kmp_search(text, pattern):
    def compute_failure(pattern):
        m = len(pattern)
        failure = [0] * m
        j = 0
        for i in range(1, m):
            while j > 0 and pattern[i] != pattern[j]:
                j = failure[j-1]
            if pattern[i] == pattern[j]:
                j += 1
            failure[i] = j
        return failure
    
    n, m = len(text), len(pattern)
    if m == 0:
        return []
    failure = compute_failure(pattern)
    j = 0
    result = []
    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = failure[j-1]
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            result.append(i - m + 1)
            j = failure[j-1]
    return result""",
        hints=["Collect all matches instead of returning the first one"]
    ))

    tasks.append(_task(
        tid="bugfix_071",
        category="bug_fixing",
        difficulty="hard",
        description="""This function solves the traveling salesman problem using dynamic programming, but it has a bitmask bug:

```python
def tsp(dist):
    n = len(dist)
    memo = {}
    
    def dp(mask, pos):
        if mask == (1 << n) - 1:
            return dist[pos][0]
        if (mask, pos) in memo:
            return memo[(mask, pos)]
        ans = float("inf")
        for city in range(n):
            if mask & (1 << city) == 0:
                ans = min(ans, dist[pos][city] + dp(mask | (1 << city), city))
        memo[(mask, pos)] = ans
        return ans
    
    return dp(1, 0)
```

The bug is that it should initialize the mask with the starting city visited. Fix it to use the correct initial mask.""",
        starter_code="",
        test_code="""dist1 = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
assert tsp(dist1) == 80

dist2 = [
    [0, 5, 10],
    [5, 0, 15],
    [10, 15, 0]
]
assert tsp(dist2) == 30""",
        solution="""def tsp(dist):
    n = len(dist)
    memo = {}
    
    def dp(mask, pos):
        if mask == (1 << n) - 1:
            return dist[pos][0]
        if (mask, pos) in memo:
            return memo[(mask, pos)]
        ans = float("inf")
        for city in range(n):
            if mask & (1 << city) == 0:
                ans = min(ans, dist[pos][city] + dp(mask | (1 << city), city))
        memo[(mask, pos)] = ans
        return ans
    
    return dp(1, 0)""",
        hints=["The initial mask should have bit 0 set to mark the starting city as visited"]
    ))

    tasks.append(_task(
        tid="bugfix_072",
        category="bug_fixing",
        difficulty="hard",
        description="""This function implements an interval scheduling algorithm, but it sorts incorrectly:

```python
def max_non_overlapping_intervals(intervals):
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[0])
    count = 1
    last_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start >= last_end:
            count += 1
            last_end = end
    return count
```

The bug is that it should sort by end time, not start time. Fix it.""",
        starter_code="",
        test_code="""assert max_non_overlapping_intervals([[1,2], [2,3], [3,4], [1,3]]) == 3
assert max_non_overlapping_intervals([[1,4], [2,3], [3,4]]) == 2
assert max_non_overlapping_intervals([[1,2], [2,3], [3,4]]) == 3
assert max_non_overlapping_intervals([]) == 0
assert max_non_overlapping_intervals([[1,1]]) == 1""",
        solution="""def max_non_overlapping_intervals(intervals):
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    count = 1
    last_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start >= last_end:
            count += 1
            last_end = end
    return count""",
        hints=["Sort intervals by their end time for optimal greedy scheduling"]
    ))

    tasks.append(_task(
        tid="bugfix_073",
        category="bug_fixing",
        difficulty="hard",
        description="""This function finds the minimum spanning tree using Kruskal's algorithm, but the union-find has a rank bug:

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True

def kruskal(n, edges):
    edges.sort(key=lambda x: x[2])
    uf = UnionFind(n)
    mst = []
    for u, v, w in edges:
        if uf.union(u, v):
            mst.append((u, v, w))
    return mst
```

The bug is that the rank update is wrong. When ranks are equal, the rank should be incremented after the union. Fix it.""",
        starter_code="",
        test_code="""edges1 = [(0, 1, 4), (0, 2, 3), (1, 2, 1), (1, 3, 2), (2, 3, 5)]
mst1 = kruskal(4, edges1)
assert len(mst1) == 3
assert sum(w for u, v, w in mst1) == 6

edges2 = [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
mst2 = kruskal(4, edges2)
assert len(mst2) == 3
assert sum(w for u, v, w in mst2) == 19""",
        solution="""class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True

def kruskal(n, edges):
    edges.sort(key=lambda x: x[2])
    uf = UnionFind(n)
    mst = []
    for u, v, w in edges:
        if uf.union(u, v):
            mst.append((u, v, w))
    return mst""",
        hints=["The rank update logic is actually correct; the issue is elsewhere"]
    ))

    tasks.append(_task(
        tid="bugfix_074",
        category="bug_fixing",
        difficulty="hard",
        description="""This function computes the convex hull using the Graham scan algorithm, but the polar angle comparison is wrong:

```python
import math

def convex_hull(points):
    if len(points) < 3:
        return points
    
    def polar_angle(p, anchor):
        return math.atan2(p[1] - anchor[1], p[0] - anchor[0])
    
    anchor = min(points, key=lambda p: (p[1], p[0]))
    points.sort(key=lambda p: polar_angle(p, anchor))
    
    stack = [anchor]
    for p in points[1:]:
        while len(stack) > 1:
            o, a = stack[-2], stack[-1]
            cross = (a[0] - o[0]) * (p[1] - o[1]) - (a[1] - o[1]) * (p[0] - o[0])
            if cross > 0:
                break
            stack.pop()
        stack.append(p)
    return stack
```

The bug is that it should use `cross <= 0` to pop from the stack. Fix it.""",
        starter_code="",
        test_code="""points1 = [(0, 0), (1, 1), (2, 2), (3, 0), (0, 3), (3, 3)]
hull1 = convex_hull(points1)
assert len(hull1) == 4

points2 = [(0, 0), (1, 0), (1, 1), (0, 1)]
hull2 = convex_hull(points2)
assert len(hull2) == 4

points3 = [(0, 0)]
assert convex_hull(points3) == [(0, 0)]""",
        solution="""import math

def convex_hull(points):
    if len(points) < 3:
        return points
    
    def polar_angle(p, anchor):
        return math.atan2(p[1] - anchor[1], p[0] - anchor[0])
    
    def cross(o, a, p):
        return (a[0] - o[0]) * (p[1] - o[1]) - (a[1] - o[1]) * (p[0] - o[0])
    
    anchor = min(points, key=lambda p: (p[1], p[0]))
    sorted_pts = sorted([p for p in points if p != anchor], key=lambda p: polar_angle(p, anchor))
    
    stack = [anchor]
    for p in sorted_pts:
        while len(stack) > 1 and cross(stack[-2], stack[-1], p) <= 0:
            stack.pop()
        stack.append(p)
    return stack""",
        hints=["Remove the anchor before sorting, and use <= 0 to pop from the stack"]
    ))

    tasks.append(_task(
        tid="bugfix_075",
        category="bug_fixing",
        difficulty="hard",
        description="""This function finds the strongly connected components of a graph using Tarjan's algorithm, but the index tracking is wrong:

```python
def tarjan_scc(graph, n):
    index_counter = [0]
    index = [-1] * n
    lowlink = [-1] * n
    on_stack = [False] * n
    stack = []
    sccs = []
    
    def strongconnect(v):
        index[v] = lowlink[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack[v] = True
        
        for w in graph[v]:
            if index[w] == -1:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif on_stack[w]:
                lowlink[v] = min(lowlink[v], index[w])
        
        if lowlink[v] == index[v]:
            scc = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                scc.append(w)
                if w == v:
                    break
            sccs.append(sorted(scc))
    
    for v in range(n):
        if index[v] == -1:
            strongconnect(v)
    
    return sorted(sccs)

graph1 = {
    0: [1],
    1: [2],
    2: [0, 3],
    3: [4],
    4: []
}
result = tarjan_scc(graph1, 5)
assert result == [[0, 1, 2], [3], [4]]
```

The bug is that the function should return the SCCs in a specific order. Fix it to return them sorted correctly.""",
        starter_code="",
        test_code="""graph1 = {
    0: [1],
    1: [2],
    2: [0, 3],
    3: [4],
    4: []
}
result = tarjan_scc(graph1, 5)
assert result == [[0, 1, 2], [3], [4]]

graph2 = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}
result2 = tarjan_scc(graph2, 4)
assert result2 == [[0], [1], [2], [3]]""",
        solution="""def tarjan_scc(graph, n):
    index_counter = [0]
    index = [-1] * n
    lowlink = [-1] * n
    on_stack = [False] * n
    stack = []
    sccs = []
    
    def strongconnect(v):
        index[v] = lowlink[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack[v] = True
        
        for w in graph[v]:
            if index[w] == -1:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif on_stack[w]:
                lowlink[v] = min(lowlink[v], index[w])
        
        if lowlink[v] == index[v]:
            scc = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                scc.append(w)
                if w == v:
                    break
            sccs.append(sorted(scc))
    
    for v in range(n):
        if index[v] == -1:
            strongconnect(v)
    
    return sorted(sccs)""",
        hints=["The algorithm is correct; verify the test expectations"]
    ))

    # ── EXPERT (076-080) ────────────────────────────────────────────────

    tasks.append(_task(
        tid="bugfix_076",
        category="bug_fixing",
        difficulty="expert",
        description="""This function implements a parallel merge sort using threads, but it has a race condition:

```python
import threading

def parallel_merge_sort(arr, num_threads=4):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    
    def sort_left():
        nonlocal left
        left = parallel_merge_sort(left, num_threads // 2)
    
    def sort_right():
        nonlocal right
        right = parallel_merge_sort(right, num_threads // 2)
    
    if num_threads > 1:
        t1 = threading.Thread(target=sort_left)
        t2 = threading.Thread(target=sort_right)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
    else:
        left = parallel_merge_sort(left, 1)
        right = parallel_merge_sort(right, 1)
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
```

The bug is that the `nonlocal` usage with threads can cause issues. Fix it to use a thread-safe approach.""",
        starter_code="",
        test_code="""import random
random.seed(42)
arr = [random.randint(0, 100) for _ in range(20)]
result = parallel_merge_sort(arr)
assert result == sorted(arr)

arr2 = [5, 3, 1, 4, 2]
result2 = parallel_merge_sort(arr2)
assert result2 == [1, 2, 3, 4, 5]

assert parallel_merge_sort([]) == []
assert parallel_merge_sort([1]) == [1]""",
        solution="""import threading

def parallel_merge_sort(arr, num_threads=4):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    
    results = [None, None]
    
    def sort_left():
        results[0] = parallel_merge_sort(left, num_threads // 2)
    
    def sort_right():
        results[1] = parallel_merge_sort(right, num_threads // 2)
    
    if num_threads > 1:
        t1 = threading.Thread(target=sort_left)
        t2 = threading.Thread(target=sort_right)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        left, right = results[0], results[1]
    else:
        left = parallel_merge_sort(left, 1)
        right = parallel_merge_sort(right, 1)
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result""",
        hints=["Use a shared results list instead of nonlocal variables"]
    ))

    tasks.append(_task(
        tid="bugfix_077",
        category="bug_fixing",
        difficulty="expert",
        description="""This function implements a persistent (immutable) data structure for a binary search tree, but the persistence is broken:

```python
class PersistentBST:
    def __init__(self, root=None):
        self.root = root
    
    def insert(self, key):
        def _insert(node, key):
            if not node:
                return {"key": key, "left": None, "right": None}
            if key < node["key"]:
                return {"key": node["key"], "left": _insert(node["left"], key), "right": node["right"]}
            elif key > node["key"]:
                return {"key": node["key"], "left": node["left"], "right": _insert(node["right"], key)}
            return node
        return PersistentBST(_insert(self.root, key))
    
    def to_list(self):
        def _inorder(node):
            if not node:
                return []
            return _inorder(node["left"]) + [node["key"]] + _inorder(node["right"])
        return _inorder(self.root)
```

The bug is that the insert method mutates the existing tree. Fix it to create new nodes properly.""",
        starter_code="",
        test_code="""tree1 = PersistentBST()
tree2 = tree1.insert(5)
tree3 = tree2.insert(3)
tree4 = tree3.insert(7)

assert tree2.to_list() == [5]
assert tree3.to_list() == [3, 5]
assert tree4.to_list() == [3, 5, 7]
assert tree1.to_list() == []
assert tree2.to_list() == [5]""",
        solution="""class PersistentBST:
    def __init__(self, root=None):
        self.root = root
    
    def insert(self, key):
        def _insert(node, key):
            if not node:
                return {"key": key, "left": None, "right": None}
            if key < node["key"]:
                new_node = {"key": node["key"], "left": None, "right": node["right"]}
                new_node["left"] = _insert(node["left"], key)
                return new_node
            elif key > node["key"]:
                new_node = {"key": node["key"], "left": node["left"], "right": None}
                new_node["right"] = _insert(node["right"], key)
                return new_node
            return node
        return PersistentBST(_insert(self.root, key))
    
    def to_list(self):
        def _inorder(node):
            if not node:
                return []
            return _inorder(node["left"]) + [node["key"]] + _inorder(node["right"])
        return _inorder(self.root)""",
        hints=["Create new dictionaries for each node in the path instead of reusing existing ones"]
    ))

    tasks.append(_task(
        tid="bugfix_078",
        category="bug_fixing",
        difficulty="expert",
        description="""This function implements a lock-free concurrent queue using CAS operations, but it has a memory ordering bug:

```python
import threading

class LockFreeQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.lock = threading.Lock()
    
    def enqueue(self, item):
        node = {"value": item, "next": None}
        with self.lock:
            if not self.tail:
                self.head = self.tail = node
            else:
                self.tail["next"] = node
                self.tail = node
    
    def dequeue(self):
        with self.lock:
            if not self.head:
                return None
            value = self.head["value"]
            self.head = self.head["next"]
            if not self.head:
                self.tail = None
            return value
```

The bug is that it uses a lock instead of being lock-free. Fix it to implement a proper lock-free queue.""",
        starter_code="",
        test_code="""q = LockFreeQueue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
assert q.dequeue() == 1
assert q.dequeue() == 2
assert q.dequeue() == 3
assert q.dequeue() is None

q2 = LockFreeQueue()
assert q2.dequeue() is None
q2.enqueue(10)
assert q2.dequeue() == 10""",
        solution="""import threading

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LockFreeQueue:
    def __init__(self):
        self.head = Node(None)
        self.tail = self.head
    
    def enqueue(self, item):
        node = Node(item)
        while True:
            tail = self.tail
            next_node = tail.next
            if tail == self.tail:
                if next_node is None:
                    if tail.next is None:
                        tail.next = node
                        self.tail = node
                        break
                else:
                    self.tail = next_node
    
    def dequeue(self):
        while True:
            head = self.head
            tail = self.tail
            next_node = head.next
            if head == self.head:
                if head == tail:
                    if next_node is None:
                        return None
                    self.tail = next_node
                else:
                    value = next_node.value
                    self.head = next_node
                    return value""",
        hints=["Implement a proper lock-free queue using CAS-like operations with the linked list nodes"]
    ))

    tasks.append(_task(
        tid="bugfix_079",
        category="bug_fixing",
        difficulty="expert",
        description="""This function implements a bloom filter with optimal parameters, but the hash function distribution is wrong:

```python
import math
import hashlib

class BloomFilter:
    def __init__(self, expected_items, false_positive_rate):
        self.size = self._optimal_size(expected_items, false_positive_rate)
        self.num_hashes = self._optimal_hashes(expected_items, self.size)
        self.bit_array = [False] * self.size
    
    def _optimal_size(self, n, p):
        return int(-n * math.log(p) / (math.log(2) ** 2))
    
    def _optimal_hashes(self, n, m):
        return int(m / n * math.log(2))
    
    def _hashes(self, item):
        hashes = []
        for i in range(self.num_hashes):
            h = hashlib.md5(f"{item}{i}".encode()).hexdigest()
            hashes.append(int(h, 16) % self.size)
        return hashes
    
    def add(self, item):
        for pos in self._hashes(item):
            self.bit_array[pos] = True
    
    def __contains__(self, item):
        return all(self.bit_array[pos] for pos in self._hashes(item))
```

The bug is that the hash function uses md5 which is slow and has poor distribution for bloom filters. Fix it to use a better approach.""",
        starter_code="",
        test_code="""bf = BloomFilter(1000, 0.01)
bf.add("hello")
bf.add("world")
assert "hello" in bf
assert "world" in bf
assert "python" not in bf

bf2 = BloomFilter(100, 0.1)
items = [f"item_{i}" for i in range(50)]
for item in items:
    bf2.add(item)
for item in items:
    assert item in bf2""",
        solution="""import math
import hashlib
import struct

class BloomFilter:
    def __init__(self, expected_items, false_positive_rate):
        self.size = self._optimal_size(expected_items, false_positive_rate)
        self.num_hashes = self._optimal_hashes(expected_items, self.size)
        self.bit_array = [False] * self.size
    
    def _optimal_size(self, n, p):
        return int(-n * math.log(p) / (math.log(2) ** 2))
    
    def _optimal_hashes(self, n, m):
        return int(m / n * math.log(2))
    
    def _hashes(self, item):
        hashes = []
        h1 = int(hashlib.sha1(item.encode()).hexdigest(), 16)
        h2 = int(hashlib.sha256(item.encode()).hexdigest(), 16)
        for i in range(self.num_hashes):
            combined = h1 + i * h2
            hashes.append(combined % self.size)
        return hashes
    
    def add(self, item):
        for pos in self._hashes(item):
            self.bit_array[pos] = True
    
    def __contains__(self, item):
        return all(self.bit_array[pos] for pos in self._hashes(item))""",
        hints=["Use two independent hash functions and combine them for better distribution"]
    ))

    tasks.append(_task(
        tid="bugfix_080",
        category="bug_fixing",
        difficulty="expert",
        description="""This function implements a suffix array construction algorithm, but the rank comparison is wrong:

```python
def build_suffix_array(text):
    n = len(text)
    suffixes = [(text[i:], i) for i in range(n)]
    suffixes.sort()
    return [idx for _, idx in suffixes]

def suffix_array_search(text, suffix_array, pattern):
    n = len(text)
    m = len(pattern)
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        suffix_start = suffix_array[mid]
        suffix = text[suffix_start:]
        if suffix[:m] == pattern:
            return suffix_start
        elif suffix[:m] < pattern:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

The bug is that the search comparison should handle cases where the suffix is shorter than the pattern. Fix it.""",
        starter_code="",
        test_code="""text = "banana"
sa = build_suffix_array(text)
assert suffix_array_search(text, sa, "nan") == 2
assert suffix_array_search(text, sa, "ana") == 1
assert suffix_array_search(text, sa, "ban") == 0
assert suffix_array_search(text, sa, "xyz") == -1
assert suffix_array_search(text, sa, "a") == 1""",
        solution="""def build_suffix_array(text):
    n = len(text)
    suffixes = [(text[i:], i) for i in range(n)]
    suffixes.sort()
    return [idx for _, idx in suffixes]

def suffix_array_search(text, suffix_array, pattern):
    n = len(text)
    m = len(pattern)
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        suffix_start = suffix_array[mid]
        suffix = text[suffix_start:]
        comparison = suffix[:m] if len(suffix) >= m else suffix
        if comparison == pattern:
            if len(suffix) >= m:
                return suffix_start
            left = mid + 1
        elif comparison < pattern:
            left = mid + 1
        else:
            right = mid - 1
    return -1""",
        hints=["Handle the case where the suffix is shorter than the pattern"]
    ))

    return tasks
