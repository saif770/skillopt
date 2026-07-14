import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ── Easy (test_001 – test_014): Write pytest test functions ──────────────

    tasks.append(_task(
        tid="test_001",
        category="testing",
        difficulty="easy",
        description="""Write pytest tests for the following function that adds two numbers:

```python
def add(a, b):
    return a + b
```

Write at least three test cases covering positive numbers, negative numbers, and zero.""",
        starter_code="",
        test_code="""import ast, re

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'add(' in solution, "Solution must call add()"
    assert 'assert' in solution, "Solution must use assert statements"
""",
        solution="""def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-1, -1) == -2

def test_add_zero():
    assert add(0, 0) == 0
""",
        hints=["Use assert to check return values", "Cover positive, negative, and zero cases"]
    ))

    tasks.append(_task(
        tid="test_002",
        category="testing",
        difficulty="easy",
        description="""Write pytest tests for this factorial function:

```python
def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

Test base cases, normal cases, and the error case for negative input.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'factorial(' in solution, "Solution must call factorial()"
    assert 'pytest.raises' in solution, "Solution should use pytest.raises for error case"
""",
        solution="""import pytest

def test_factorial_zero():
    assert factorial(0) == 1

def test_factorial_positive():
    assert factorial(5) == 120

def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)
""",
        hints=["Use pytest.raises for exception testing", "Test factorial(0) == 1"]
    ))

    tasks.append(_task(
        tid="test_003",
        category="testing",
        difficulty="easy",
        description="""Write tests for the is_palindrome function:

```python
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]
```

Test true palindromes, non-palindromes, and empty string.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'is_palindrome(' in solution, "Solution must call is_palindrome()"
    assert 'True' in solution or 'true' in solution, "Solution should check for True result"
""",
        solution="""def test_palindrome_even():
    assert is_palindrome("abba") is True

def test_palindrome_odd():
    assert is_palindrome("racecar") is True

def test_not_palindrome():
    assert is_palindrome("hello") is False

def test_empty_string():
    assert is_palindrome("") is True
""",
        hints=["Test strings of different lengths", "Test case sensitivity handling"]
    ))

    tasks.append(_task(
        tid="test_004",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `clamp` function:

```python
def clamp(value, min_val, max_val):
    return max(min_val, min(value, max_val))
```

Test value within range, below min, above min, below max, above max.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'clamp(' in solution, "Solution must call clamp()"
    assert 'assert' in solution, "Solution must use assert"
""",
        solution="""def test_clamp_within_range():
    assert clamp(5, 1, 10) == 5

def test_clamp_below_min():
    assert clamp(-5, 0, 10) == 0

def test_clamp_above_max():
    assert clamp(15, 0, 10) == 10

def test_clamp_at_boundary():
    assert clamp(0, 0, 10) == 0
    assert clamp(10, 0, 10) == 10
""",
        hints=["Test boundary values explicitly", "Test all three branches"]
    ))

    tasks.append(_task(
        tid="test_005",
        category="testing",
        difficulty="easy",
        description="""Write tests for this `fizzbuzz` function:

```python
def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    return str(n)
```

Test FizzBuzz, Fizz, Buzz, and normal number cases.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'fizzbuzz(' in solution, "Solution must call fizzbuzz()"
""",
        solution="""def test_fizzbuzz_normal():
    assert fizzbuzz(1) == "1"

def test_fizzbuzz_fizz():
    assert fizzbuzz(3) == "Fizz"

def test_fizzbuzz_buzz():
    assert fizzbuzz(5) == "Buzz"

def test_fizzbuzz_fizzbuzz():
    assert fizzbuzz(15) == "FizzBuzz"
""",
        hints=["Test divisibility by 3, 5, and 15 separately"]
    ))

    tasks.append(_task(
        tid="test_006",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `reverse_string` function:

```python
def reverse_string(s):
    return s[::-1]
```

Test empty string, single char, multi-char, and palindrome.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'reverse_string(' in solution, "Solution must call reverse_string()"
""",
        solution="""def test_reverse_empty():
    assert reverse_string("") == ""

def test_reverse_single():
    assert reverse_string("a") == "a"

def test_reverse_multi():
    assert reverse_string("abc") == "cba"

def test_reverse_palindrome():
    assert reverse_string("aba") == "aba"
""",
        hints=["Include empty and single character cases"]
    ))

    tasks.append(_task(
        tid="test_007",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `is_even` function:

```python
def is_even(n):
    return n % 2 == 0
```

Test with even, odd, zero, and negative numbers.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'is_even(' in solution, "Solution must call is_even()"
""",
        solution="""def test_even_positive():
    assert is_even(4) is True

def test_odd_positive():
    assert is_even(3) is False

def test_zero():
    assert is_even(0) is True

def test_negative_even():
    assert is_even(-2) is True
""",
        hints=["Test both True and False return values"]
    ))

    tasks.append(_task(
        tid="test_008",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `capitalize_words` function:

```python
def capitalize_words(s):
    return " ".join(word.capitalize() for word in s.split())
```

Test normal sentence, empty string, single word, and multiple spaces.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'capitalize_words(' in solution, "Solution must call capitalize_words()"
""",
        solution="""def test_capitalize_normal():
    assert capitalize_words("hello world") == "Hello World"

def test_capitalize_single():
    assert capitalize_words("python") == "Python"

def test_capitalize_empty():
    assert capitalize_words("") == ""

def test_capitalize_already_capitalized():
    assert capitalize_words("Hello World") == "Hello World"
""",
        hints=["Check that each word's first letter is uppercase"]
    ))

    tasks.append(_task(
        tid="test_009",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `max_of_three` function:

```python
def max_of_three(a, b, c):
    return max(a, b, c)
```

Test where each argument is the maximum, and test ties.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'max_of_three(' in solution, "Solution must call max_of_three()"
""",
        solution="""def test_max_first():
    assert max_of_three(5, 3, 1) == 5

def test_max_second():
    assert max_of_three(3, 7, 1) == 7

def test_max_third():
    assert max_of_three(1, 3, 9) == 9

def test_max_tie():
    assert max_of_three(5, 5, 3) == 5
""",
        hints=["Test each position as the maximum"]
    ))

    tasks.append(_task(
        tid="test_010",
        category="testing",
        difficulty="easy",
        description="""Write tests for this `count_vowels` function:

```python
def count_vowels(s):
    return sum(1 for c in s.lower() if c in 'aeiou')
```

Test with vowels, no vowels, mixed case, and empty string.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'count_vowels(' in solution, "Solution must call count_vowels()"
""",
        solution="""def test_vowels_all():
    assert count_vowels("aeiou") == 5

def test_no_vowels():
    assert count_vowels("bcdfg") == 0

def test_mixed_case():
    assert count_vowels("Hello World") == 3

def test_empty():
    assert count_vowels("") == 0
""",
        hints=["Verify case-insensitivity", "Test empty string"]
    ))

    tasks.append(_task(
        tid="test_011",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `area_of_circle` function:

```python
import math
def area_of_circle(radius):
    return math.pi * radius ** 2
```

Test with radius 0, 1, and a larger value.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'area_of_circle(' in solution, "Solution must call area_of_circle()"
    assert 'pytest.approx' in solution or 'approx' in solution, "Use pytest.approx for float comparison"
""",
        solution="""import pytest
import math

def test_area_zero():
    assert area_of_circle(0) == pytest.approx(0)

def test_area_one():
    assert area_of_circle(1) == pytest.approx(math.pi)

def test_area_large():
    assert area_of_circle(5) == pytest.approx(math.pi * 25)
""",
        hints=["Use pytest.approx for floating point comparisons"]
    ))

    tasks.append(_task(
        tid="test_012",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `split_and_join` function:

```python
def split_and_join(s, delimiter):
    return delimiter.join(s.split())
```

Test splitting by different delimiters.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'split_and_join(' in solution, "Solution must call split_and_join()"
""",
        solution="""def test_split_comma():
    assert split_and_join("a b c", ",") == "a,b,c"

def test_split_dash():
    assert split_and_join("hello world", "-") == "hello-world"

def test_split_space():
    assert split_and_join("one two three", " ") == "one two three"
""",
        hints=["Test with different delimiter strings"]
    ))

    tasks.append(_task(
        tid="test_013",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `average` function:

```python
def average(numbers):
    if not numbers:
        raise ValueError("empty list")
    return sum(numbers) / len(numbers)
```

Test normal list, single element, and error on empty list.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'average(' in solution, "Solution must call average()"
    assert 'pytest.raises' in solution, "Use pytest.raises for the ValueError case"
""",
        solution="""import pytest

def test_average_normal():
    assert average([1, 2, 3, 4, 5]) == 3.0

def test_average_single():
    assert average([10]) == 10.0

def test_average_empty():
    with pytest.raises(ValueError):
        average([])
""",
        hints=["Use pytest.raises for exception testing"]
    ))

    tasks.append(_task(
        tid="test_014",
        category="testing",
        difficulty="easy",
        description="""Write tests for the `remove_duplicates` function:

```python
def remove_duplicates(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
```

Test with duplicates, no duplicates, empty list, and preserve order.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'remove_duplicates(' in solution, "Solution must call remove_duplicates()"
""",
        solution="""def test_remove_dupes():
    assert remove_duplicates([1, 2, 2, 3, 3, 3]) == [1, 2, 3]

def test_no_dupes():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]

def test_empty():
    assert remove_duplicates([]) == []

def test_preserves_order():
    assert remove_duplicates([3, 1, 2, 1, 3]) == [3, 1, 2]
""",
        hints=["Verify order is preserved after deduplication"]
    ))

    # ── Medium (test_015 – test_049): Fixtures, mocks, parametrize, edge cases ──

    tasks.append(_task(
        tid="test_015",
        category="testing",
        difficulty="medium",
        description="""Write tests using a pytest fixture for this BankAccount class:

```python
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
```

Create a fixture that returns a BankAccount with balance 100. Use it in all tests.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert '@pytest.fixture' in solution, "Solution must define a pytest fixture"
    assert 'def account' in solution or 'def setup' in solution or 'def new_account' in solution, "Fixture should create a BankAccount"
""",
        solution="""import pytest

@pytest.fixture
def account():
    return BankAccount(100)

def test_deposit(account):
    account.deposit(50)
    assert account.balance == 150

def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 70

def test_withdraw_insufficient(account):
    with pytest.raises(ValueError):
        account.withdraw(200)

def test_deposit_negative(account):
    with pytest.raises(ValueError):
        account.deposit(-10)
""",
        hints=["Define a @pytest.fixture that returns BankAccount(100)"]
    ))

    tasks.append(_task(
        tid="test_016",
        category="testing",
        difficulty="medium",
        description="""Write tests using `unittest.mock.patch` for this function that calls an external API:

```python
import requests

def get_user_data(user_id):
    response = requests.get(f"https://api.example.com/users/{user_id}")
    response.raise_for_status()
    return response.json()
```

Mock `requests.get` to return fake data and verify correct URL construction.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'patch' in solution, "Solution must use mock.patch"
    assert 'requests' in solution, "Solution must reference requests"
    assert 'get_user_data(' in solution, "Solution must call get_user_data()"
""",
        solution="""from unittest.mock import patch, MagicMock

@patch('requests.get')
def test_get_user_data(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = {"id": 1, "name": "Alice"}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = get_user_data(1)
    assert result == {"id": 1, "name": "Alice"}
    mock_get.assert_called_once_with("https://api.example.com/users/1")

@patch('requests.get')
def test_get_user_data_error(mock_get):
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = Exception("404 Not Found")
    mock_get.return_value = mock_response

    with pytest.raises(Exception):
        get_user_data(999)
""",
        hints=["Use @patch decorator to mock requests.get", "Verify the constructed URL"]
    ))

    tasks.append(_task(
        tid="test_017",
        category="testing",
        difficulty="medium",
        description="""Write parametrized tests for the `is_prime` function:

```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
```

Use `@pytest.mark.parametrize` to test multiple prime and non-prime numbers.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    assert 'parametrize' in solution, "Solution must use @pytest.mark.parametrize"
    assert 'is_prime(' in solution, "Solution must call is_prime()"
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 1, "Solution must have at least one test function"
""",
        solution="""import pytest

@pytest.mark.parametrize("n,expected", [
    (2, True),
    (3, True),
    (5, True),
    (7, True),
    (11, True),
    (4, False),
    (6, False),
    (9, False),
    (1, False),
    (0, False),
    (-1, False),
])
def test_is_prime(n, expected):
    assert is_prime(n) is expected
""",
        hints=["Include both primes and composites", "Test edge cases like 0, 1, negative"]
    ))

    tasks.append(_task(
        tid="test_018",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `TextProcessor` class that depends on a database:

```python
class TextProcessor:
    def __init__(self, db):
        self.db = db
    def word_count(self, text):
        words = text.split()
        count = len(words)
        self.db.log_query("word_count", count)
        return count
    def search_word(self, text, word):
        found = word.lower() in text.lower()
        self.db.log_query("search_word", found)
        return found
```

Mock the `db` dependency and verify interactions.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'MagicMock' in solution or 'mock' in solution.lower(), "Solution must use mocking"
    assert 'log_query' in solution, "Solution should verify log_query was called"
""",
        solution="""from unittest.mock import MagicMock

def test_word_count():
    mock_db = MagicMock()
    processor = TextProcessor(mock_db)
    result = processor.word_count("hello world foo")
    assert result == 3
    mock_db.log_query.assert_called_once_with("word_count", 3)

def test_search_word_found():
    mock_db = MagicMock()
    processor = TextProcessor(mock_db)
    result = processor.search_word("Hello World", "world")
    assert result is True
    mock_db.log_query.assert_called_once_with("search_word", True)

def test_search_word_not_found():
    mock_db = MagicMock()
    processor = TextProcessor(mock_db)
    result = processor.search_word("Hello World", "python")
    assert result is False
""",
        hints=["Create a MagicMock for the db", "Use assert_called_once_with to verify interactions"]
    ))

    tasks.append(_task(
        tid="test_019",
        category="testing",
        difficulty="medium",
        description="""Write edge-case tests for the `safe_divide` function:

```python
def safe_divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
```

Test normal division, division by zero, negative numbers, floating point, and zero numerator.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'pytest.raises' in solution, "Use pytest.raises for ZeroDivisionError"
    assert 'safe_divide(' in solution, "Solution must call safe_divide()"
""",
        solution="""import pytest

def test_normal_divide():
    assert safe_divide(10, 2) == 5.0

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        safe_divide(1, 0)

def test_negative():
    assert safe_divide(-10, 2) == -5.0

def test_float():
    assert safe_divide(1, 3) == pytest.approx(0.333333)

def test_zero_numerator():
    assert safe_divide(0, 5) == 0.0
""",
        hints=["Include ZeroDivisionError in pytest.raises", "Use pytest.approx for float comparisons"]
    ))

    tasks.append(_task(
        tid="test_020",
        category="testing",
        difficulty="medium",
        description="""Write tests for the async function using pytest-asyncio:

```python
import aiohttp
import asyncio

async def fetch_url(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return await response.text()
```

Mock aiohttp and test the async function.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith('test_')]
    assert len(func_defs) >= 1, f"Expected at least 1 test function, got {len(func_defs)}"
    assert 'async' in solution, "Solution must use async tests"
    assert '@pytest.mark.asyncio' in solution, "Solution must use @pytest.mark.asyncio"
""",
        solution="""import pytest
import asyncio
from unittest.mock import AsyncMock, patch, MagicMock

@pytest.mark.asyncio
async def test_fetch_url():
    mock_response = AsyncMock()
    mock_response.text = AsyncMock(return_value="<html>OK</html>")
    mock_response.__aenter__ = AsyncMock(return_value=mock_response)
    mock_response.__aexit__ = AsyncMock(return_value=False)

    mock_session = AsyncMock()
    mock_session.get = MagicMock(return_value=mock_response)
    mock_session.__aenter__ = AsyncMock(return_value=mock_session)
    mock_session.__aexit__ = AsyncMock(return_value=False)

    with patch('aiohttp.ClientSession', return_value=mock_session):
        result = await fetch_url("https://example.com")
        assert result == "<html>OK</html>"
""",
        hints=["Use @pytest.mark.asyncio for async tests", "Mock the session context manager chain"]
    ))

    tasks.append(_task(
        tid="test_021",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Cache` class methods and properties:

```python
class Cache:
    def __init__(self, max_size=10):
        self._data = {}
        self._max_size = max_size
    @property
    def size(self):
        return len(self._data)
    @property
    def max_size(self):
        return self._max_size
    def get(self, key):
        return self._data.get(key)
    def set(self, key, value):
        if len(self._data) >= self._max_size:
            self._data.pop(next(iter(self._data)))
        self._data[key] = value
```

Test get, set, size property, max_size property, and eviction behavior.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert '.size' in solution, "Solution should test the size property"
    assert '.max_size' in solution or 'max_size' in solution, "Solution should test max_size"
""",
        solution="""def test_cache_set_get():
    cache = Cache(max_size=5)
    cache.set("a", 1)
    assert cache.get("a") == 1

def test_cache_get_missing():
    cache = Cache()
    assert cache.get("missing") is None

def test_cache_size():
    cache = Cache()
    assert cache.size == 0
    cache.set("x", 10)
    assert cache.size == 1

def test_cache_eviction():
    cache = Cache(max_size=2)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("c", 3)
    assert cache.size == 2
    assert cache.get("a") is None
    assert cache.get("c") == 3
""",
        hints=["Test property access with dot notation", "Verify eviction when cache is full"]
    ))

    tasks.append(_task(
        tid="test_022",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `EventEmitter` class:

```python
class EventEmitter:
    def __init__(self):
        self._listeners = {}
    def on(self, event, callback):
        self._listeners.setdefault(event, []).append(callback)
    def emit(self, event, *args, **kwargs):
        for cb in self._listeners.get(event, []):
            cb(*args, **kwargs)
    def remove_listener(self, event, callback):
        if event in self._listeners:
            self._listeners[event] = [cb for cb in self._listeners[event] if cb != callback]
```

Test registration, emission, and removal of listeners.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'on(' in solution, "Solution should test on() method"
    assert 'emit(' in solution, "Solution should test emit() method"
""",
        solution="""from unittest.mock import MagicMock

def test_on_and_emit():
    emitter = EventEmitter()
    callback = MagicMock()
    emitter.on("data", callback)
    emitter.emit("data", "hello")
    callback.assert_called_once_with("hello")

def test_multiple_listeners():
    emitter = EventEmitter()
    cb1 = MagicMock()
    cb2 = MagicMock()
    emitter.on("data", cb1)
    emitter.on("data", cb2)
    emitter.emit("data", 42)
    cb1.assert_called_once_with(42)
    cb2.assert_called_once_with(42)

def test_remove_listener():
    emitter = EventEmitter()
    callback = MagicMock()
    emitter.on("data", callback)
    emitter.remove_listener("data", callback)
    emitter.emit("data")
    callback.assert_not_called()
""",
        hints=["Use MagicMock to track callback invocations"]
    ))

    tasks.append(_task(
        tid="test_023",
        category="testing",
        difficulty="medium",
        description="""Write parametrized tests for this `normalize` function:

```python
def normalize(s, case="lower"):
    result = s.strip()
    if case == "lower":
        return result.lower()
    elif case == "upper":
        return result.upper()
    return result
```

Use @pytest.mark.parametrize to test different case modes and edge cases.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    assert 'parametrize' in solution, "Solution must use @pytest.mark.parametrize"
    assert 'normalize(' in solution, "Solution must call normalize()"
""",
        solution="""import pytest

@pytest.mark.parametrize("input_str,case,expected", [
    ("  Hello  ", "lower", "hello"),
    ("  Hello  ", "upper", "HELLO"),
    ("  Hello  ", "none", "Hello"),
    ("", "lower", ""),
    ("ABC", "lower", "abc"),
    ("abc", "upper", "ABC"),
])
def test_normalize(input_str, case, expected):
    assert normalize(input_str, case) == expected
""",
        hints=["Combine input, mode, and expected in parametrize tuples"]
    ))

    tasks.append(_task(
        tid="test_024",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Retry` context manager:

```python
class Retry:
    def __init__(self, max_attempts=3):
        self.max_attempts = max_attempts
        self.attempts = 0
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.attempts += 1
            if self.attempts < self.max_attempts:
                return True
        return False
```

Test successful execution, retry behavior, and max attempts exhaustion.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'with' in solution, "Solution must test context manager with 'with' statement"
""",
        solution="""def test_retry_success():
    with Retry() as r:
        pass
    assert r.attempts == 0

def test_retry_exhausted():
    import pytest
    with pytest.raises(ValueError):
        with Retry(max_attempts=2) as r:
            raise ValueError("fail")
    assert r.attempts == 1

def test_retry_succeeds_after_failures():
    call_count = 0
    with Retry(max_attempts=3) as r:
        call_count += 1
        if call_count < 3:
            raise RuntimeError("not yet")
    assert r.attempts == 2
""",
        hints=["Test both the context manager protocol and retry counting"]
    ))

    tasks.append(_task(
        tid="test_025",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `FileManager` using `tmp_path` fixture:

```python
import os

class FileManager:
    def __init__(self, base_dir):
        self.base_dir = base_dir
    def write(self, filename, content):
        path = os.path.join(self.base_dir, filename)
        with open(path, 'w') as f:
            f.write(content)
        return path
    def read(self, filename):
        path = os.path.join(self.base_dir, filename)
        with open(path, 'r') as f:
            return f.read()
    def exists(self, filename):
        return os.path.exists(os.path.join(self.base_dir, filename))
```

Use pytest's `tmp_path` fixture for file I/O tests.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'tmp_path' in solution, "Solution must use tmp_path fixture"
    assert 'FileManager(' in solution, "Solution must instantiate FileManager"
""",
        solution="""def test_write_and_read(tmp_path):
    fm = FileManager(str(tmp_path))
    fm.write("test.txt", "hello world")
    assert fm.read("test.txt") == "hello world"

def test_exists(tmp_path):
    fm = FileManager(str(tmp_path))
    assert fm.exists("test.txt") is False
    fm.write("test.txt", "content")
    assert fm.exists("test.txt") is True

def test_overwrite(tmp_path):
    fm = FileManager(str(tmp_path))
    fm.write("test.txt", "first")
    fm.write("test.txt", "second")
    assert fm.read("test.txt") == "second"
""",
        hints=["Use tmp_path as a fixture parameter", "Test write, read, and exists"]
    ))

    tasks.append(_task(
        tid="test_026",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `LRUCache` class:

```python
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self._cache = {}
        self._order = []
    def get(self, key):
        if key in self._cache:
            self._order.remove(key)
            self._order.append(key)
            return self._cache[key]
        return -1
    def put(self, key, value):
        if key in self._cache:
            self._order.remove(key)
        elif len(self._cache) >= self.capacity:
            oldest = self._order.pop(0)
            del self._cache[oldest]
        self._cache[key] = value
        self._order.append(key)
```

Test get/put, capacity eviction, and access order updates.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'LRUCache(' in solution, "Solution must instantiate LRUCache"
""",
        solution="""def test_lru_get_put():
    cache = LRUCache(2)
    cache.put("a", 1)
    assert cache.get("a") == 1

def test_lru_eviction():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    assert cache.get("a") == -1
    assert cache.get("c") == 3

def test_lru_access_updates_order():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    assert cache.get("a") == 1
    assert cache.get("b") == -1
""",
        hints=["Test that accessing an item prevents its eviction"]
    ))

    tasks.append(_task(
        tid="test_027",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `RetryDecorator` function decorator:

```python
import time

def retry(max_attempts=3, delay=0.01):
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    time.sleep(delay)
            raise last_exc
        return wrapper
    return decorator
```

Test successful call, retry then success, and max attempts exceeded.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert '@retry' in solution or 'retry(' in solution, "Solution must use the retry decorator"
""",
        solution="""import pytest

def test_retry_success():
    @retry(max_attempts=3, delay=0)
    def succeed():
        return 42
    assert succeed() == 42

def test_retry_eventually_succeeds():
    call_count = 0
    @retry(max_attempts=3, delay=0)
    def flaky():
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise RuntimeError("fail")
        return "ok"
    assert flaky() == "ok"
    assert call_count == 3

def test_retry_exhausted():
    @retry(max_attempts=2, delay=0)
    def always_fail():
        raise ValueError("always")
    with pytest.raises(ValueError):
        always_fail()
""",
        hints=["Use a counter variable to track attempts", "Test the decorator with a function that fails then succeeds"]
    ))

    tasks.append(_task(
        tid="test_028",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `QueryBuilder` class:

```python
class QueryBuilder:
    def __init__(self):
        self._table = None
        self._conditions = []
        self._limit_val = None
    def table(self, name):
        self._table = name
        return self
    def where(self, condition):
        self._conditions.append(condition)
        return self
    def limit(self, n):
        self._limit_val = n
        return self
    def build(self):
        query = f"SELECT * FROM {self._table}"
        if self._conditions:
            query += " WHERE " + " AND ".join(self._conditions)
        if self._limit_val is not None:
            query += f" LIMIT {self._limit_val}"
        return query
```

Test fluent API chaining, single/multiple conditions, and limit.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'QueryBuilder(' in solution, "Solution must instantiate QueryBuilder"
    assert '.build()' in solution, "Solution must call .build()"
""",
        solution="""def test_basic_query():
    q = QueryBuilder().table("users").build()
    assert q == "SELECT * FROM users"

def test_with_where():
    q = QueryBuilder().table("users").where("age > 18").build()
    assert q == "SELECT * FROM users WHERE age > 18"

def test_multiple_where():
    q = (QueryBuilder().table("users")
         .where("age > 18")
         .where("active = true")
         .build())
    assert q == "SELECT * FROM users WHERE age > 18 AND active = true"

def test_with_limit():
    q = QueryBuilder().table("users").limit(10).build()
    assert q == "SELECT * FROM users LIMIT 10"
""",
        hints=["Test the fluent interface by chaining method calls"]
    ))

    tasks.append(_task(
        tid="test_029",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Observable` decorator:

```python
def observable(cls):
    original_init = cls.__init__
    def new_init(self, *args, **kwargs):
        self._observers = []
        original_init(self, *args, **kwargs)
    cls.__init__ = new_init

    def subscribe(self, observer):
        self._observers.append(observer)

    def notify(self, event):
        for obs in self._observers:
            obs(event)

    cls.subscribe = subscribe
    cls.notify = notify
    return cls
```

Test that decorated class supports subscribe and notify.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert '@observable' in solution, "Solution must use @observable decorator"
    assert 'subscribe' in solution, "Solution must test subscribe"
    assert 'notify' in solution, "Solution must test notify"
""",
        solution="""from unittest.mock import MagicMock

def observable(cls):
    original_init = cls.__init__
    def new_init(self, *args, **kwargs):
        self._observers = []
        original_init(self, *args, **kwargs)
    cls.__init__ = new_init
    def subscribe(self, observer):
        self._observers.append(observer)
    def notify(self, event):
        for obs in self._observers:
            obs(event)
    cls.subscribe = subscribe
    cls.notify = notify
    return cls

@observable
class Button:
    def __init__(self, label):
        self.label = label

def test_subscribe_and_notify():
    btn = Button("Click")
    callback = MagicMock()
    btn.subscribe(callback)
    btn.notify("clicked")
    callback.assert_called_once_with("clicked")

def test_multiple_subscribers():
    btn = Button("Click")
    cb1 = MagicMock()
    cb2 = MagicMock()
    btn.subscribe(cb1)
    btn.subscribe(cb2)
    btn.notify("event")
    cb1.assert_called_once_with("event")
    cb2.assert_called_once_with("event")
""",
        hints=["Use the @observable decorator on a test class", "Verify callbacks are invoked with correct arguments"]
    ))

    tasks.append(_task(
        tid="test_030",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Validator` class with error collection:

```python
class Validator:
    def __init__(self):
        self.errors = []
    def add_error(self, field, message):
        self.errors.append({"field": field, "message": message})
    def is_valid(self):
        return len(self.errors) == 0
    def get_errors_for(self, field):
        return [e for e in self.errors if e["field"] == field]
```

Test adding errors, validity check, and field-specific error retrieval.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'Validator(' in solution, "Solution must instantiate Validator"
""",
        solution="""def test_valid_initially():
    v = Validator()
    assert v.is_valid() is True
    assert v.errors == []

def test_add_error():
    v = Validator()
    v.add_error("email", "required")
    assert v.is_valid() is False
    assert len(v.errors) == 1

def test_get_errors_for_field():
    v = Validator()
    v.add_error("email", "required")
    v.add_error("name", "too short")
    v.add_error("email", "invalid format")
    email_errors = v.get_errors_for("email")
    assert len(email_errors) == 2
    assert all(e["field"] == "email" for e in email_errors)
""",
        hints=["Test the is_valid() return value after adding errors"]
    ))

    tasks.append(_task(
        tid="test_031",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Throttle` decorator that limits call frequency:

```python
import time

def throttle(interval):
    def decorator(func):
        last_called = [0.0]
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            if elapsed < interval:
                raise RuntimeError("Throttled")
            last_called[0] = time.time()
            return func(*args, **kwargs)
        return wrapper
    return decorator
```

Test that rapid calls are throttled and calls after interval succeed.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert '@throttle' in solution or 'throttle(' in solution, "Solution must use the throttle decorator"
    assert 'pytest.raises' in solution, "Solution should test throttle exception"
""",
        solution="""import pytest
import time

def throttle(interval):
    def decorator(func):
        last_called = [0.0]
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            if elapsed < interval:
                raise RuntimeError("Throttled")
            last_called[0] = time.time()
            return func(*args, **kwargs)
        return wrapper
    return decorator

@throttle(0.1)
def limited():
    return "ok"

def test_throttle_allows_first_call():
    assert limited() == "ok"

def test_throttle_blocks_rapid_call():
    limited()
    with pytest.raises(RuntimeError):
        limited()

def test_throttle_allows_after_interval():
    limited()
    time.sleep(0.15)
    assert limited() == "ok"
""",
        hints=["Test the first call succeeds, second is blocked", "Sleep longer than interval to test recovery"]
    ))

    tasks.append(_task(
        tid="test_032",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `BinaryTree` class:

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.val] + inorder(node.right)

def tree_height(node):
    if node is None:
        return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))
```

Test inorder traversal and height calculation for various tree shapes.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'TreeNode(' in solution, "Solution must create TreeNode instances"
""",
        solution="""def test_inorder_empty():
    assert inorder(None) == []

def test_inorder_single():
    node = TreeNode(1)
    assert inorder(node) == [1]

def test_inorder_complex():
    #     2
    #    / \
    #   1   3
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    assert inorder(root) == [1, 2, 3]

def test_height_empty():
    assert tree_height(None) == 0

def test_height_balanced():
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    assert tree_height(root) == 2

def test_height_left_skewed():
    root = TreeNode(1, TreeNode(2, TreeNode(3)))
    assert tree_height(root) == 3
""",
        hints=["Build tree structures with nested TreeNode constructors"]
    ))

    tasks.append(_task(
        tid="test_033",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Pipeline` class that chains transformations:

```python
class Pipeline:
    def __init__(self):
        self._steps = []
    def add_step(self, func):
        self._steps.append(func)
        return self
    def execute(self, value):
        result = value
        for step in self._steps:
            result = step(result)
        return result
```

Test single step, chained steps, and empty pipeline.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'Pipeline(' in solution, "Solution must instantiate Pipeline"
    assert '.add_step(' in solution, "Solution must call add_step()"
    assert '.execute(' in solution, "Solution must call execute()"
""",
        solution="""def test_single_step():
    p = Pipeline()
    p.add_step(lambda x: x * 2)
    assert p.execute(5) == 10

def test_chained_steps():
    p = Pipeline()
    p.add_step(lambda x: x + 1)
    p.add_step(lambda x: x * 2)
    assert p.execute(3) == 8  # (3+1)*2

def test_empty_pipeline():
    p = Pipeline()
    assert p.execute(42) == 42

def test_string_pipeline():
    p = Pipeline()
    p.add_step(str.strip)
    p.add_step(str.upper)
    assert p.execute("  hello  ") == "HELLO"
""",
        hints=["Test lambda functions as pipeline steps"]
    ))

    tasks.append(_task(
        tid="test_034",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `StatefulSet` class:

```python
class StatefulSet:
    def __init__(self):
        self._items = []
        self._history = []
    def add(self, item):
        if item not in self._items:
            self._items.append(item)
            self._history.append(("add", item))
    def remove(self, item):
        if item in self._items:
            self._items.remove(item)
            self._history.append(("remove", item))
    def contains(self, item):
        return item in self._items
    def get_history(self):
        return list(self._history)
```

Test add, remove, contains, and operation history tracking.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'StatefulSet(' in solution, "Solution must instantiate StatefulSet"
    assert 'get_history' in solution, "Solution must test get_history()"
""",
        solution="""def test_add_and_contains():
    s = StatefulSet()
    s.add(1)
    assert s.contains(1) is True

def test_add_duplicate():
    s = StatefulSet()
    s.add(1)
    s.add(1)
    assert len(s.get_history()) == 1

def test_remove():
    s = StatefulSet()
    s.add(1)
    s.remove(1)
    assert s.contains(1) is False

def test_history():
    s = StatefulSet()
    s.add("a")
    s.add("b")
    s.remove("a")
    assert s.get_history() == [("add", "a"), ("add", "b"), ("remove", "a")]
""",
        hints=["Verify history is a copy, not a reference", "Test that duplicates are not added"]
    ))

    tasks.append(_task(
        tid="test_035",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `RateLimiter` class:

```python
import time

class RateLimiter:
    def __init__(self, max_calls, period):
        self.max_calls = max_calls
        self.period = period
        self._calls = []
    def allow(self):
        now = time.time()
        self._calls = [t for t in self._calls if now - t < self.period]
        if len(self._calls) < self.max_calls:
            self._calls.append(now)
            return True
        return False
```

Test that calls within limit are allowed and excess calls are rejected.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'RateLimiter(' in solution, "Solution must instantiate RateLimiter"
    assert '.allow()' in solution, "Solution must call .allow()"
""",
        solution="""def test_allows_within_limit():
    limiter = RateLimiter(max_calls=3, period=1.0)
    assert limiter.allow() is True
    assert limiter.allow() is True
    assert limiter.allow() is True

def test_rejects_over_limit():
    limiter = RateLimiter(max_calls=2, period=1.0)
    assert limiter.allow() is True
    assert limiter.allow() is True
    assert limiter.allow() is False
""",
        hints=["Test multiple calls in sequence", "Verify the allow() return value"]
    ))

    tasks.append(_task(
        tid="test_036",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Middleware` chain:

```python
class MiddlewareChain:
    def __init__(self):
        self._middlewares = []
    def use(self, middleware):
        self._middlewares.append(middleware)
    def execute(self, request):
        def dispatch(index, req):
            if index >= len(self._middlewares):
                return {"status": 200, "body": "OK"}
            return self._middlewares[index](req, lambda r: dispatch(index + 1, r))
        return dispatch(0, request)
```

Each middleware is `fn(request, next_fn)`. Test that middlewares chain correctly.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'MiddlewareChain(' in solution, "Solution must instantiate MiddlewareChain"
    assert '.use(' in solution, "Solution must call .use()"
""",
        solution="""def test_no_middleware():
    chain = MiddlewareChain()
    result = chain.execute({})
    assert result == {"status": 200, "body": "OK"}

def test_single_middleware():
    chain = MiddlewareChain()
    def add_header(req, next_fn):
        resp = next_fn(req)
        resp["X-Custom"] = "yes"
        return resp
    chain.use(add_header)
    result = chain.execute({})
    assert result["X-Custom"] == "yes"

def test_chained_middlewares():
    chain = MiddlewareChain()
    def log(req, next_fn):
        req["logged"] = True
        return next_fn(req)
    def auth(req, next_fn):
        req["authenticated"] = True
        return next_fn(req)
    chain.use(log)
    chain.use(auth)
    result = chain.execute({})
    assert result["status"] == 200
""",
        hints=["Middleware signature is fn(request, next_fn)", "Each middleware calls next_fn to continue the chain"]
    ))

    tasks.append(_task(
        tid="test_037",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `ObservableProperty` descriptor:

```python
class ObservableProperty:
    def __init__(self):
        self._value = None
        self._observers = []
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return obj.__dict__.get('_value', self._value)
    def __set__(self, obj, value):
        old = obj.__dict__.get('_value', self._value)
        obj.__dict__['_value'] = value
        for obs in self._observers:
            obs(obj, old, value)
    def observe(self, callback):
        self._observers.append(callback)
```

Test get/set and observer notification on change.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'ObservableProperty' in solution, "Solution must use ObservableProperty"
""",
        solution="""from unittest.mock import MagicMock

class ObservableProperty:
    def __init__(self):
        self._value = None
        self._observers = []
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return obj.__dict__.get('_value', self._value)
    def __set__(self, obj, value):
        old = obj.__dict__.get('_value', self._value)
        obj.__dict__['_value'] = value
        for obs in self._observers:
            obs(obj, old, value)
    def observe(self, callback):
        self._observers.append(callback)

class MyClass:
    name = ObservableProperty()

def test_get_set():
    obj = MyClass()
    obj.name = "Alice"
    assert obj.name == "Alice"

def test_observer_notified():
    prop = MyClass.name
    callback = MagicMock()
    prop.observe(callback)
    obj = MyClass()
    obj.name = "Bob"
    callback.assert_called_once()
    args = callback.call_args[0]
    assert args[1] is None  # old value
    assert args[2] == "Bob"  # new value
""",
        hints=["Test that setting the property triggers observers", "Observer receives (instance, old_value, new_value)"]
    ))

    tasks.append(_task(
        tid="test_038",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `CircuitBreaker` class:

```python
class CircuitBreaker:
    def __init__(self, failure_threshold=3, recovery_timeout=1.0):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self._failures = 0
        self._state = "closed"
        self._last_failure_time = 0
    def call(self, func, *args, **kwargs):
        if self._state == "open":
            import time
            if time.time() - self._last_failure_time > self.recovery_timeout:
                self._state = "half-open"
            else:
                raise RuntimeError("Circuit is open")
        try:
            result = func(*args, **kwargs)
            self._failures = 0
            self._state = "closed"
            return result
        except Exception as e:
            self._failures += 1
            if self._failures >= self.failure_threshold:
                self._state = "open"
                import time
                self._last_failure_time = time.time()
            raise
```

Test closed, open, and half-open states.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'CircuitBreaker(' in solution, "Solution must instantiate CircuitBreaker"
""",
        solution="""import pytest
import time

def test_closed_allows_calls():
    cb = CircuitBreaker(failure_threshold=3)
    result = cb.call(lambda: 42)
    assert result == 42

def test_opens_after_failures():
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=10)
    def fail():
        raise ValueError("boom")
    cb.call(fail)
    with pytest.raises(ValueError):
        cb.call(fail)
    with pytest.raises(RuntimeError, match="open"):
        cb.call(lambda: "nope")

def test_half_open_after_recovery():
    cb = CircuitBreaker(failure_threshold=1, recovery_timeout=0.05)
    def fail():
        raise ValueError("fail")
    cb.call(fail)
    time.sleep(0.1)
    result = cb.call(lambda: "recovered")
    assert result == "recovered"
""",
        hints=["Test the state transitions: closed -> open -> half-open -> closed"]
    ))

    tasks.append(_task(
        tid="test_039",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `EventBus` with subscribe/publish:

```python
class EventBus:
    def __init__(self):
        self._handlers = {}
    def subscribe(self, event_type, handler):
        self._handlers.setdefault(event_type, []).append(handler)
    def publish(self, event):
        for handler in self._handlers.get(type(event), []):
            handler(event)
```

Test subscribing handlers and publishing events.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'EventBus(' in solution, "Solution must instantiate EventBus"
    assert 'subscribe' in solution, "Solution must test subscribe"
    assert 'publish' in solution, "Solution must test publish"
""",
        solution="""from unittest.mock import MagicMock

class UserCreated:
    def __init__(self, user_id):
        self.user_id = user_id

def test_subscribe_and_publish():
    bus = EventBus()
    handler = MagicMock()
    bus.subscribe(UserCreated, handler)
    event = UserCreated(42)
    bus.publish(event)
    handler.assert_called_once_with(event)

def test_no_handler():
    bus = EventBus()
    bus.publish(UserCreated(1))  # Should not raise
""",
        hints=["Define an event class to use as the event type", "Verify handler receives the published event"]
    ))

    tasks.append(_task(
        tid="test_040",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Config` class with nested dot-notation access:

```python
class Config:
    def __init__(self, data):
        self._data = data
    def __getattr__(self, name):
        if name.startswith('_'):
            raise AttributeError(name)
        try:
            value = self._data[name]
        except KeyError:
            raise AttributeError(f"No attribute '{name}'")
        if isinstance(value, dict):
            return Config(value)
        return value
    def get(self, name, default=None):
        return self._data.get(name, default)
```

Test attribute access, nested configs, missing attributes, and get with default.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'Config(' in solution, "Solution must instantiate Config"
""",
        solution="""import pytest

def test_simple_access():
    c = Config({"host": "localhost", "port": 8080})
    assert c.host == "localhost"
    assert c.port == 8080

def test_nested_access():
    c = Config({"db": {"host": "db.local", "port": 5432}})
    assert c.db.host == "db.local"

def test_missing_attribute():
    c = Config({})
    with pytest.raises(AttributeError):
        _ = c.missing

def test_get_with_default():
    c = Config({})
    assert c.get("missing", "fallback") == "fallback"
""",
        hints=["Test that nested dicts become Config objects", "Verify AttributeError for missing keys"]
    ))

    tasks.append(_task(
        tid="test_041",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `BatchProcessor` class:

```python
class BatchProcessor:
    def __init__(self, batch_size):
        self.batch_size = batch_size
        self._buffer = []
        self._processed = []
    def add(self, item):
        self._buffer.append(item)
        if len(self._buffer) >= self.batch_size:
            self._flush()
    def flush(self):
        self._flush()
    def _flush(self):
        if self._buffer:
            self._processed.append(list(self._buffer))
            self._buffer = []
    def get_processed(self):
        return list(self._processed)
```

Test automatic batching, manual flush, and processed output.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'BatchProcessor(' in solution, "Solution must instantiate BatchProcessor"
""",
        solution="""def test_auto_batch():
    bp = BatchProcessor(batch_size=3)
    bp.add(1)
    bp.add(2)
    bp.add(3)
    assert bp.get_processed() == [[1, 2, 3]]

def test_manual_flush():
    bp = BatchProcessor(batch_size=5)
    bp.add(1)
    bp.add(2)
    bp.flush()
    assert bp.get_processed() == [[1, 2]]

def test_multiple_batches():
    bp = BatchProcessor(batch_size=2)
    bp.add(1)
    bp.add(2)
    bp.add(3)
    bp.add(4)
    assert bp.get_processed() == [[1, 2], [3, 4]]

def test_partial_batch():
    bp = BatchProcessor(batch_size=3)
    bp.add(1)
    bp.flush()
    assert bp.get_processed() == [[1]]
""",
        hints=["Test that items accumulate until batch_size is reached"]
    ))

    tasks.append(_task(
        tid="test_042",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `MonitoredFunction` wrapper:

```python
import time

def monitored(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        try:
            result = func(*args, **kwargs)
            wrapper.last_result = result
            wrapper.last_duration = time.time() - start
            wrapper.call_count += 1
            return result
        except Exception as e:
            wrapper.last_error = e
            wrapper.error_count += 1
            raise
    wrapper.call_count = 0
    wrapper.error_count = 0
    wrapper.last_result = None
    wrapper.last_error = None
    wrapper.last_duration = 0.0
    return wrapper
```

Test call counting, result tracking, duration measurement, and error tracking.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert '@monitored' in solution or 'monitored(' in solution, "Solution must use the monitored decorator"
    assert 'call_count' in solution, "Solution must check call_count"
""",
        solution="""import pytest
import time

def monitored(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        try:
            result = func(*args, **kwargs)
            wrapper.last_result = result
            wrapper.last_duration = time.time() - start
            wrapper.call_count += 1
            return result
        except Exception as e:
            wrapper.last_error = e
            wrapper.error_count += 1
            raise
    wrapper.call_count = 0
    wrapper.error_count = 0
    wrapper.last_result = None
    wrapper.last_error = None
    wrapper.last_duration = 0.0
    return wrapper

@monitored
def add(a, b):
    return a + b

@monitored
def fail():
    raise ValueError("oops")

def test_call_count():
    add(1, 2)
    add(3, 4)
    assert add.call_count == 2

def test_last_result():
    add(10, 20)
    assert add.last_result == 30

def test_error_tracking():
    with pytest.raises(ValueError):
        fail()
    assert fail.error_count == 1
    assert isinstance(fail.last_error, ValueError)
""",
        hints=["Test that call_count increments on each call", "Test error_count increments on exception"]
    ))

    tasks.append(_task(
        tid="test_043",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Version` class with comparison operators:

```python
class Version:
    def __init__(self, version_str):
        parts = version_str.split(".")
        self.major = int(parts[0])
        self.minor = int(parts[1])
        self.patch = int(parts[2]) if len(parts) > 2 else 0
    def __eq__(self, other):
        return (self.major, self.minor, self.patch) == (other.major, other.minor, other.patch)
    def __lt__(self, other):
        return (self.major, self.minor, self.patch) < (other.major, other.minor, other.patch)
    def __le__(self, other):
        return self == other or self < other
    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"
```

Test equality, less-than, less-than-or-equal, and string representation.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'Version(' in solution, "Solution must instantiate Version"
""",
        solution="""def test_version_equal():
    assert Version("1.2.3") == Version("1.2.3")

def test_version_less_than():
    assert Version("1.0.0") < Version("2.0.0")
    assert Version("1.1.0") < Version("1.2.0")
    assert Version("1.0.0") < Version("1.0.1")

def test_version_less_equal():
    assert Version("1.0.0") <= Version("1.0.0")
    assert Version("1.0.0") <= Version("1.0.1")

def test_version_str():
    assert str(Version("1.2.3")) == "1.2.3"
    assert str(Version("0.1")) == "0.1.0"
""",
        hints=["Test all comparison operators", "Verify string output format"]
    ))

    tasks.append(_task(
        tid="test_044",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `ExpressionEvaluator` class:

```python
class ExpressionEvaluator:
    def __init__(self):
        self._vars = {}
    def set_var(self, name, value):
        self._vars[name] = value
    def evaluate(self, expression):
        allowed = {**self._vars, "abs": abs, "min": min, "max": max}
        return eval(expression, {"__builtins__": {}}, allowed)
```

Test basic expressions, variable substitution, and use of built-in functions.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'ExpressionEvaluator(' in solution, "Solution must instantiate ExpressionEvaluator"
""",
        solution="""def test_basic_expression():
    ev = ExpressionEvaluator()
    assert ev.evaluate("2 + 3") == 5

def test_variable_substitution():
    ev = ExpressionEvaluator()
    ev.set_var("x", 10)
    ev.set_var("y", 5)
    assert ev.evaluate("x + y") == 15

def test_built_in_functions():
    ev = ExpressionEvaluator()
    ev.set_var("x", -3)
    assert ev.evaluate("abs(x)") == 3
    assert ev.evaluate("min(1, 2, 3)") == 1
""",
        hints=["Test eval with different variable configurations"]
    ))

    tasks.append(_task(
        tid="test_045",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Semaphore` class:

```python
import threading

class Semaphore:
    def __init__(self, max_permits):
        self._max = max_permits
        self._permits = max_permits
        self._lock = threading.Lock()
    def acquire(self):
        with self._lock:
            if self._permits > 0:
                self._permits -= 1
                return True
            return False
    def release(self):
        with self._lock:
            if self._permits < self._max:
                self._permits += 1
    @property
    def available(self):
        return self._permits
```

Test acquire, release, max permits, and blocking behavior.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'Semaphore(' in solution, "Solution must instantiate Semaphore"
""",
        solution="""def test_acquire():
    sem = Semaphore(2)
    assert sem.acquire() is True
    assert sem.available == 1

def test_acquire_all():
    sem = Semaphore(1)
    assert sem.acquire() is True
    assert sem.acquire() is False

def test_release():
    sem = Semaphore(1)
    sem.acquire()
    sem.release()
    assert sem.available == 1

def test_release_no_exceed():
    sem = Semaphore(2)
    sem.release()
    assert sem.available == 2
""",
        hints=["Test that acquire returns True/False based on availability"]
    ))

    tasks.append(_task(
        tid="test_046",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `Timer` context manager:

```python
import time

class Timer:
    def __init__(self):
        self.elapsed = 0.0
        self._start = None
    def __enter__(self):
        self._start = time.time()
        return self
    def __exit__(self, *args):
        self.elapsed = time.time() - self._start
```

Test that elapsed time is measured and is non-negative.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'Timer(' in solution, "Solution must instantiate Timer"
    assert 'with' in solution, "Solution must use with statement"
""",
        solution="""import time

def test_timer_measures_elapsed():
    with Timer() as t:
        time.sleep(0.05)
    assert t.elapsed >= 0.04

def test_timer_zero_if_no_wait():
    with Timer() as t:
        pass
    assert t.elapsed >= 0
""",
        hints=["Use time.sleep to create measurable elapsed time"]
    ))

    tasks.append(_task(
        tid="test_047",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `LazyProperty` descriptor:

```python
class LazyProperty:
    def __init__(self, func):
        self.func = func
        self.attrname = None
    def __set_name__(self, owner, name):
        self.attrname = name
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        val = self.func(obj)
        setattr(obj, self.attrname, val)
        return val
```

Test that computation is deferred and cached after first access.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'LazyProperty' in solution, "Solution must use LazyProperty"
""",
        solution="""import pytest

class LazyProperty:
    def __init__(self, func):
        self.func = func
        self.attrname = None
    def __set_name__(self, owner, name):
        self.attrname = name
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        val = self.func(obj)
        setattr(obj, self.attrname, val)
        return val

class Circle:
    def __init__(self, radius):
        self.radius = radius
        self.call_count = 0

    @LazyProperty
    def area(self):
        self.call_count += 1
        return 3.14159 * self.radius ** 2

def test_lazy_property_returns_value():
    c = Circle(5)
    assert c.area == pytest.approx(78.53975)

def test_lazy_property_caches():
    c = Circle(5)
    _ = c.area
    _ = c.area
    assert c.call_count == 1
""",
        hints=["Track computation calls to verify caching", "Use pytest.approx for float comparison"]
    ))

    tasks.append(_task(
        tid="test_048",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `OrderedDict` implementation:

```python
class OrderedDict:
    def __init__(self):
        self._keys = []
        self._data = {}
    def __setitem__(self, key, value):
        if key not in self._data:
            self._keys.append(key)
        self._data[key] = value
    def __getitem__(self, key):
        return self._data[key]
    def __delitem__(self, key):
        if key in self._data:
            del self._data[key]
            self._keys.remove(key)
    def keys(self):
        return list(self._keys)
    def items(self):
        return [(k, self._data[k]) for k in self._keys]
```

Test insertion order, deletion, and iteration order.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'OrderedDict(' in solution, "Solution must instantiate OrderedDict"
""",
        solution="""def test_insertion_order():
    od = OrderedDict()
    od["c"] = 3
    od["a"] = 1
    od["b"] = 2
    assert od.keys() == ["c", "a", "b"]

def test_update_existing():
    od = OrderedDict()
    od["a"] = 1
    od["a"] = 2
    assert od.keys() == ["a"]
    assert od["a"] == 2

def test_delete():
    od = OrderedDict()
    od["a"] = 1
    od["b"] = 2
    del od["a"]
    assert od.keys() == ["b"]

def test_items():
    od = OrderedDict()
    od["x"] = 10
    od["y"] = 20
    assert od.items() == [("x", 10), ("y", 20)]
""",
        hints=["Verify order is preserved after updates and deletions"]
    ))

    tasks.append(_task(
        tid="test_049",
        category="testing",
        difficulty="medium",
        description="""Write tests for the `StateMachine` class:

```python
class StateMachine:
    def __init__(self, initial_state):
        self._state = initial_state
        self._transitions = {}
    def add_transition(self, event, from_state, to_state):
        self._transitions.setdefault(from_state, {})[event] = to_state
    def send(self, event):
        transitions = self._transitions.get(self._state, {})
        if event not in transitions:
            raise ValueError(f"No transition for '{event}' from state '{self._state}'")
        self._state = transitions[event]
    @property
    def state(self):
        return self._state
```

Test valid transitions, invalid transitions, and state property.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'StateMachine(' in solution, "Solution must instantiate StateMachine"
    assert 'pytest.raises' in solution, "Solution should test invalid transitions"
""",
        solution="""import pytest

def test_initial_state():
    sm = StateMachine("idle")
    assert sm.state == "idle"

def test_valid_transition():
    sm = StateMachine("idle")
    sm.add_transition("start", "idle", "running")
    sm.send("start")
    assert sm.state == "running"

def test_invalid_transition():
    sm = StateMachine("idle")
    with pytest.raises(ValueError):
        sm.send("unknown")

def test_chain_transitions():
    sm = StateMachine("off")
    sm.add_transition("power", "off", "on")
    sm.add_transition("power", "on", "off")
    sm.send("power")
    assert sm.state == "on"
    sm.send("power")
    assert sm.state == "off"
""",
        hints=["Test that ValueError is raised for invalid transitions"]
    ))

    # ── Hard (test_050 – test_066): Complex testing scenarios ──────────────

    tasks.append(_task(
        tid="test_050",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `ConnectionPool` class with thread-safe operations:

```python
import threading

class ConnectionPool:
    def __init__(self, factory, max_size=5):
        self._factory = factory
        self._max_size = max_size
        self._pool = []
        self._lock = threading.Lock()
        self._checked_out = 0
    def acquire(self):
        with self._lock:
            if self._pool:
                self._checked_out += 1
                return self._pool.pop()
            if self._checked_out < self._max_size:
                self._checked_out += 1
                return self._factory()
            raise RuntimeError("Pool exhausted")
    def release(self, conn):
        with self._lock:
            self._checked_out -= 1
            if len(self._pool) < self._max_size:
                self._pool.append(conn)
    @property
    def available(self):
        return len(self._pool)
```

Test acquire/release cycle, pool exhaustion, and thread safety.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'ConnectionPool(' in solution, "Solution must instantiate ConnectionPool"
    assert 'threading' in solution, "Solution should test concurrent access"
""",
        solution="""import pytest
import threading

def test_acquire_release():
    pool = ConnectionPool(factory=lambda: "conn", max_size=2)
    conn = pool.acquire()
    assert conn == "conn"
    pool.release(conn)
    assert pool.available == 1

def test_pool_exhaustion():
    pool = ConnectionPool(factory=lambda: "conn", max_size=1)
    pool.acquire()
    with pytest.raises(RuntimeError):
        pool.acquire()

def test_thread_safety():
    pool = ConnectionPool(factory=lambda: threading.current_thread().name, max_size=5)
    results = []
    errors = []

    def worker():
        try:
            conn = pool.acquire()
            results.append(conn)
            pool.release(conn)
        except Exception as e:
            errors.append(e)

    threads = [threading.Thread(target=worker) for _ in range(20)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(errors) == 0
    assert len(results) == 20
""",
        hints=["Use threading.Thread to test concurrent access", "Verify no errors occur under contention"]
    ))

    tasks.append(_task(
        tid="test_051",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `SQLQueryBuilder` that builds parameterized queries:

```python
class SQLQueryBuilder:
    def __init__(self):
        self._table = None
        self._select = ["*"]
        self._where_clauses = []
        self._params = []
        self._order = None
        self._limit = None
    def select(self, *columns):
        self._select = list(columns)
        return self
    def from_table(self, table):
        self._table = table
        return self
    def where(self, clause, *params):
        self._where_clauses.append(clause)
        self._params.extend(params)
        return self
    def order_by(self, column, desc=False):
        direction = "DESC" if desc else "ASC"
        self._order = f"{column} {direction}"
        return self
    def limit(self, n):
        self._limit = n
        return self
    def build(self):
        query = f"SELECT {', '.join(self._select)} FROM {self._table}"
        if self._where_clauses:
            query += " WHERE " + " AND ".join(self._where_clauses)
        if self._order:
            query += f" ORDER BY {self._order}"
        if self._limit is not None:
            query += f" LIMIT {self._limit}"
        return query, tuple(self._params)
```

Test full query building, parameter collection, and all clause combinations.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'SQLQueryBuilder(' in solution, "Solution must instantiate SQLQueryBuilder"
    assert '.build()' in solution, "Solution must call .build()"
""",
        solution="""def test_basic_select():
    q, params = SQLQueryBuilder().from_table("users").build()
    assert q == "SELECT * FROM users"
    assert params == ()

def test_select_columns():
    q, params = SQLQueryBuilder().select("id", "name").from_table("users").build()
    assert q == "SELECT id, name FROM users"

def test_where_with_params():
    q, params = (SQLQueryBuilder()
        .from_table("users")
        .where("age > ?", 18)
        .build())
    assert "WHERE age > ?" in q
    assert params == (18,)

def test_order_and_limit():
    q, _ = (SQLQueryBuilder()
        .from_table("users")
        .order_by("name", desc=True)
        .limit(10)
        .build())
    assert "ORDER BY name DESC" in q
    assert "LIMIT 10" in q
""",
        hints=["Verify both the query string and parameter tuple from build()"]
    ))

    tasks.append(_task(
        tid="test_052",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `CachingProxy` that caches remote calls:

```python
import time

class CachingProxy:
    def __init__(self, remote, ttl=1.0):
        self._remote = remote
        self._ttl = ttl
        self._cache = {}
    def get(self, key):
        if key in self._cache:
            val, ts = self._cache[key]
            if time.time() - ts < self._ttl:
                return val
        val = self._remote.get(key)
        self._cache[key] = (val, time.time())
        return val
    def invalidate(self, key):
        self._cache.pop(key, None)
```

Test cache hit, cache miss, TTL expiration, and invalidation.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'CachingProxy(' in solution, "Solution must instantiate CachingProxy"
    assert 'MagicMock' in solution or 'mock' in solution.lower(), "Solution should mock the remote"
""",
        solution="""from unittest.mock import MagicMock
import time

def test_cache_hit():
    remote = MagicMock()
    remote.get.return_value = 42
    proxy = CachingProxy(remote, ttl=10)
    assert proxy.get("key1") == 42
    assert proxy.get("key1") == 42
    assert remote.get.call_count == 1

def test_cache_miss_different_keys():
    remote = MagicMock()
    remote.get.side_effect = lambda k: f"val_{k}"
    proxy = CachingProxy(remote, ttl=10)
    assert proxy.get("a") == "val_a"
    assert proxy.get("b") == "val_b"
    assert remote.get.call_count == 2

def test_invalidation():
    remote = MagicMock()
    remote.get.return_value = "old"
    proxy = CachingProxy(remote, ttl=10)
    proxy.get("key")
    proxy.invalidate("key")
    remote.get.return_value = "new"
    assert proxy.get("key") == "new"
    assert remote.get.call_count == 2
""",
        hints=["Use MagicMock with side_effect for different keys", "Test invalidation forces a new remote call"]
    ))

    tasks.append(_task(
        tid="test_053",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `Saga` pattern that orchestrates distributed transactions:

```python
class Saga:
    def __init__(self):
        self._steps = []
        self._compensations = []
    def step(self, action, compensation):
        self._steps.append(action)
        self._compensations.append(compensation)
        return self
    def execute(self):
        completed = []
        try:
            for action in self._steps:
                action()
                completed.append(action)
        except Exception as e:
            for comp in reversed(completed):
                comp_index = self._steps.index(comp)
                self._compensations[comp_index]()
            raise
```

Test successful execution, failure with compensation, and compensation order.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 2, f"Expected at least 2 test functions, got {len(func_defs)}"
    assert 'Saga(' in solution, "Solution must instantiate Saga"
    assert 'compensation' in solution.lower() or 'compensat' in solution.lower(), "Solution must test compensation"
""",
        solution="""from unittest.mock import MagicMock

def test_successful_execution():
    saga = Saga()
    step1 = MagicMock()
    step2 = MagicMock()
    comp1 = MagicMock()
    comp2 = MagicMock()
    saga.step(step1, comp1).step(step2, comp2)
    saga.execute()
    step1.assert_called_once()
    step2.assert_called_once()
    comp1.assert_not_called()
    comp2.assert_not_called()

def test_failure_triggers_compensation():
    saga = Saga()
    step1 = MagicMock()
    step2 = MagicMock(side_effect=RuntimeError("fail"))
    comp1 = MagicMock()
    comp2 = MagicMock()
    saga.step(step1, comp1).step(step2, comp2)
    import pytest
    with pytest.raises(RuntimeError):
        saga.execute()
    comp1.assert_called_once()
    comp2.assert_not_called()
""",
        hints=["Use MagicMock.side_effect to simulate failure", "Verify compensation is called in reverse order"]
    ))

    tasks.append(_task(
        tid="test_054",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `StreamProcessor` that processes event streams:

```python
class StreamProcessor:
    def __init__(self):
        self._handlers = {}
        self._buffer = []
    def on(self, event_type, handler):
        self._handlers.setdefault(event_type, []).append(handler)
    def push(self, event):
        self._buffer.append(event)
    def process(self):
        results = []
        for event in self._buffer:
            handlers = self._handlers.get(event["type"], [])
            for handler in handlers:
                results.append(handler(event))
        self._buffer.clear()
        return results
    def buffer_size(self):
        return len(self._buffer)
```

Test event routing, handler invocation, buffer management, and mixed event types.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'StreamProcessor(' in solution, "Solution must instantiate StreamProcessor"
""",
        solution="""from unittest.mock import MagicMock

def test_event_routing():
    sp = StreamProcessor()
    handler = MagicMock(return_value="processed")
    sp.on("click", handler)
    sp.push({"type": "click", "x": 10})
    results = sp.process()
    assert results == ["processed"]
    handler.assert_called_once_with({"type": "click", "x": 10})

def test_no_handler():
    sp = StreamProcessor()
    sp.push({"type": "unknown"})
    results = sp.process()
    assert results == []

def test_buffer_management():
    sp = StreamProcessor()
    sp.push({"type": "a"})
    sp.push({"type": "b"})
    assert sp.buffer_size() == 2
    sp.process()
    assert sp.buffer_size() == 0

def test_multiple_handlers():
    sp = StreamProcessor()
    h1 = MagicMock(return_value=1)
    h2 = MagicMock(return_value=2)
    sp.on("data", h1)
    sp.on("data", h2)
    sp.push({"type": "data"})
    results = sp.process()
    assert results == [1, 2]
""",
        hints=["Test that unhandled events are silently skipped", "Verify buffer clears after processing"]
    ))

    tasks.append(_task(
        tid="test_055",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `DependencyInjector` container:

```python
class DependencyInjector:
    def __init__(self):
        self._singletons = {}
        self._factories = {}
    def register_singleton(self, name, instance):
        self._singletons[name] = instance
    def register_factory(self, name, factory):
        self._factories[name] = factory
    def resolve(self, name):
        if name in self._singletons:
            return self._singletons[name]
        if name in self._factories:
            return self._factories[name]()
        raise KeyError(f"No registration for '{name}'")
    def has(self, name):
        return name in self._singletons or name in self._factories
```

Test singleton resolution, factory creation, missing dependency, and has check.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'DependencyInjector(' in solution, "Solution must instantiate DependencyInjector"
    assert 'pytest.raises' in solution, "Solution should test missing dependency"
""",
        solution="""import pytest

def test_singleton():
    di = DependencyInjector()
    obj = {"key": "value"}
    di.register_singleton("config", obj)
    assert di.resolve("config") is obj

def test_factory_creates_new():
    di = DependencyInjector()
    di.register_factory("service", lambda: {"new": True})
    s1 = di.resolve("service")
    s2 = di.resolve("service")
    assert s1 == s2
    assert s1 is not s2

def test_missing_dependency():
    di = DependencyInjector()
    with pytest.raises(KeyError):
        di.resolve("nonexistent")

def test_has():
    di = DependencyInjector()
    assert di.has("x") is False
    di.register_singleton("x", 1)
    assert di.has("x") is True
""",
        hints=["Use `is` to verify singleton identity", "Use `is not` to verify factory creates new instances"]
    ))

    tasks.append(_task(
        tid="test_056",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `EventSourcedEntity` that rebuilds state from events:

```python
class Event:
    def __init__(self, event_type, data):
        self.type = event_type
        self.data = data

class EventSourcedEntity:
    def __init__(self, entity_id):
        self.entity_id = entity_id
        self._events = []
        self._state = {}
    def apply(self, event):
        self._events.append(event)
        self._reduce(event)
    def _reduce(self, event):
        if event.type == "created":
            self._state = {"id": self.entity_id, **event.data}
        elif event.type == "updated":
            self._state.update(event.data)
        elif event.type == "deleted":
            self._state = {}
    def get_state(self):
        return dict(self._state)
    def get_events(self):
        return list(self._events)
    @classmethod
    def from_events(cls, entity_id, events):
        entity = cls(entity_id)
        for event in events:
            entity.apply(event)
        return entity
```

Test state evolution through events, rebuild from events, and event history.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'EventSourcedEntity(' in solution, "Solution must instantiate EventSourcedEntity"
    assert 'from_events' in solution, "Solution must test from_events classmethod"
""",
        solution="""def test_created_event():
    e = EventSourcedEntity("u1")
    e.apply(Event("created", {"name": "Alice"}))
    assert e.get_state() == {"id": "u1", "name": "Alice"}

def test_updated_event():
    e = EventSourcedEntity("u1")
    e.apply(Event("created", {"name": "Alice"}))
    e.apply(Event("updated", {"name": "Bob"}))
    assert e.get_state()["name"] == "Bob"

def test_deleted_event():
    e = EventSourcedEntity("u1")
    e.apply(Event("created", {"name": "Alice"}))
    e.apply(Event("deleted", {}))
    assert e.get_state() == {}

def test_from_events():
    events = [
        Event("created", {"x": 1}),
        Event("updated", {"x": 2}),
    ]
    e = EventSourcedEntity.from_events("e1", events)
    assert e.get_state() == {"id": "e1", "x": 2}
    assert len(e.get_events()) == 2
""",
        hints=["Test the full lifecycle: create -> update -> delete", "Test the from_events classmethod reconstructs state"]
    ))

    tasks.append(_task(
        tid="test_057",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `TaskScheduler` that manages scheduled tasks:

```python
import heapq
import time

class TaskScheduler:
    def __init__(self):
        self._queue = []
        self._counter = 0
    def schedule(self, func, delay):
        execute_at = time.time() + delay
        heapq.heappush(self._queue, (execute_at, self._counter, func))
        self._counter += 1
    def pending_count(self):
        return len(self._queue)
    def pop_due(self):
        now = time.time()
        due = []
        while self._queue and self._queue[0][0] <= now:
            _, _, func = heapq.heappop(self._queue)
            due.append(func)
        return due
```

Test scheduling, pending count, and popping due tasks.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'TaskScheduler(' in solution, "Solution must instantiate TaskScheduler"
""",
        solution="""def test_schedule_adds_task():
    scheduler = TaskScheduler()
    scheduler.schedule(lambda: None, delay=10)
    assert scheduler.pending_count() == 1

def test_pop_due_empty():
    scheduler = TaskScheduler()
    assert scheduler.pop_due() == []

def test_pop_due_with_expired():
    scheduler = TaskScheduler()
    scheduler.schedule(lambda: "done", delay=-1)
    due = scheduler.pop_due()
    assert len(due) == 1
    assert due[0]() == "done"
    assert scheduler.pending_count() == 0
""",
        hints=["Use negative delay to create immediately due tasks", "Test that pop_due removes tasks from queue"]
    ))

    tasks.append(_task(
        tid="test_058",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `ObjectPool` with resource management:

```python
class ObjectPool:
    def __init__(self, factory, max_size=10):
        self._factory = factory
        self._max_size = max_size
        self._available = []
        self._in_use = set()
    def acquire(self):
        if self._available:
            obj = self._available.pop()
        elif len(self._in_use) < self._max_size:
            obj = self._factory()
        else:
            raise RuntimeError("Pool exhausted")
        self._in_use.add(id(obj))
        return obj
    def release(self, obj):
        self._in_use.discard(id(obj))
        if len(self._available) < self._max_size:
            self._available.append(obj)
    @property
    def stats(self):
        return {"available": len(self._available), "in_use": len(self._in_use)}
```

Test acquire/release, pool exhaustion, and stats tracking.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'ObjectPool(' in solution, "Solution must instantiate ObjectPool"
""",
        solution="""import pytest

def test_acquire_creates_object():
    pool = ObjectPool(factory=lambda: {"id": 1}, max_size=2)
    obj = pool.acquire()
    assert obj == {"id": 1}
    assert pool.stats["in_use"] == 1

def test_release_makes_available():
    pool = ObjectPool(factory=lambda: {"id": 1}, max_size=2)
    obj = pool.acquire()
    pool.release(obj)
    assert pool.stats["available"] == 1
    assert pool.stats["in_use"] == 0

def test_pool_exhaustion():
    pool = ObjectPool(factory=lambda: "x", max_size=1)
    pool.acquire()
    with pytest.raises(RuntimeError):
        pool.acquire()
""",
        hints=["Use stats property to verify pool state", "Test exhaustion raises RuntimeError"]
    ))

    tasks.append(_task(
        tid="test_059",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `Cons` linked list:

```python
class Cons:
    def __init__(self, head, tail=None):
        self.head = head
        self.tail = tail
    @staticmethod
    def from_list(items):
        if not items:
            return None
        return Cons(items[0], Cons.from_list(items[1:]))
    def to_list(self):
        result = []
        current = self
        while current:
            result.append(current.head)
            current = current.tail
        return result
    def length(self):
        return len(self.to_list())
    def map(self, fn):
        if self is None:
            return None
        return Cons(fn(self.head), self.tail.map(fn) if self.tail else None)
```

Test construction, from_list, to_list, length, and map operations.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'Cons(' in solution, "Solution must use Cons"
""",
        solution="""def test_cons_single():
    c = Cons(1)
    assert c.head == 1
    assert c.tail is None

def test_from_list():
    c = Cons.from_list([1, 2, 3])
    assert c.to_list() == [1, 2, 3]

def test_length():
    c = Cons.from_list([1, 2, 3, 4])
    assert c.length() == 4

def test_map():
    c = Cons.from_list([1, 2, 3])
    mapped = c.map(lambda x: x * 2)
    assert mapped.to_list() == [2, 4, 6]

def test_empty():
    assert Cons.from_list([]) is None
""",
        hints=["Test the static from_list method", "Test map produces a new list"]
    ))

    tasks.append(_task(
        tid="test_060",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `MiddlewareStack` that processes requests through layers:

```python
class MiddlewareStack:
    def __init__(self):
        self._middlewares = []
    def use(self, middleware):
        self._middlewares.append(middleware)
        return self
    def process(self, request):
        def chain(index, req):
            if index >= len(self._middlewares):
                return {"status": 200, "body": "OK", "processed_by": []}
            result = self._middlewares[index](req, lambda r: chain(index + 1, r))
            return result
        return chain(0, request)
```

Each middleware is `fn(request, next_fn)`. It can modify request/response.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'MiddlewareStack(' in solution, "Solution must instantiate MiddlewareStack"
""",
        solution="""def test_empty_stack():
    stack = MiddlewareStack()
    result = stack.process({})
    assert result["status"] == 200

def test_single_middleware():
    stack = MiddlewareStack()
    def logger(req, next_fn):
        resp = next_fn(req)
        resp["processed_by"].append("logger")
        return resp
    stack.use(logger)
    result = stack.process({})
    assert result["processed_by"] == ["logger"]

def test_middleware_order():
    stack = MiddlewareStack()
    def a(req, next_fn):
        resp = next_fn(req)
        resp["processed_by"].append("a")
        return resp
    def b(req, next_fn):
        resp = next_fn(req)
        resp["processed_by"].append("b")
        return resp
    stack.use(a).use(b)
    result = stack.process({})
    assert result["processed_by"] == ["b", "a"]
""",
        hints=["Middleware order matters: first added wraps outermost", "Test that processed_by list reflects execution order"]
    ))

    tasks.append(_task(
        tid="test_061",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `PatternMatcher` that matches string patterns:

```python
import re

class PatternMatcher:
    def __init__(self):
        self._patterns = []
    def add_pattern(self, pattern, handler):
        compiled = re.compile(pattern)
        self._patterns.append((compiled, handler))
        return self
    def match(self, text):
        for compiled, handler in self._patterns:
            m = compiled.match(text)
            if m:
                return handler(m)
        return None
```

Test pattern matching, handler invocation, no-match case, and multiple patterns.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'PatternMatcher(' in solution, "Solution must instantiate PatternMatcher"
    assert 'add_pattern' in solution, "Solution must call add_pattern()"
""",
        solution="""def test_basic_match():
    pm = PatternMatcher()
    pm.add_pattern(r"hello (\\w+)", lambda m: f"greet {m.group(1)}")
    assert pm.match("hello world") == "greet world"

def test_no_match():
    pm = PatternMatcher()
    pm.add_pattern(r"^\\d+$", lambda m: "number")
    assert pm.match("abc") is None

def test_first_match_wins():
    pm = PatternMatcher()
    pm.add_pattern(r"\\w+", lambda m: "first")
    pm.add_pattern(r"\\w+", lambda m: "second")
    assert pm.match("test") == "first"
""",
        hints=["Use regex patterns like r'\\d+' for number matching", "Test that the first matching pattern wins"]
    ))

    tasks.append(_task(
        tid="test_062",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `ImmutableMap` class:

```python
class ImmutableMap:
    def __init__(self, data=None):
        self._data = dict(data) if data else {}
    def __getitem__(self, key):
        return self._data[key]
    def __contains__(self, key):
        return key in self._data
    def set(self, key, value):
        new_data = dict(self._data)
        new_data[key] = value
        return ImmutableMap(new_data)
    def remove(self, key):
        new_data = {k: v for k, v in self._data.items() if k != key}
        return ImmutableMap(new_data)
    def items(self):
        return list(self._data.items())
    def __len__(self):
        return len(self._data)
```

Test immutability (set/remove return new instances), access, and len.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'ImmutableMap(' in solution, "Solution must instantiate ImmutableMap"
""",
        solution="""def test_get_item():
    m = ImmutableMap({"a": 1, "b": 2})
    assert m["a"] == 1

def test_set_returns_new():
    m1 = ImmutableMap({"a": 1})
    m2 = m1.set("b", 2)
    assert "b" in m2
    assert "b" not in m1
    assert m1 is not m2

def test_remove_returns_new():
    m1 = ImmutableMap({"a": 1, "b": 2})
    m2 = m1.remove("a")
    assert "a" not in m2
    assert "a" in m1

def test_len():
    m = ImmutableMap({"x": 1, "y": 2, "z": 3})
    assert len(m) == 3
""",
        hints=["Use `is not` to verify new instances are created", "Test original map is unchanged after set/remove"]
    ))

    tasks.append(_task(
        tid="test_063",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `Channel` class for inter-thread communication:

```python
import threading
import queue

class Channel:
    def __init__(self, capacity=0):
        self._queue = queue.Queue(maxsize=capacity)
    def send(self, item):
        self._queue.put(item)
    def receive(self, timeout=None):
        return self._queue.get(timeout=timeout)
    def close(self):
        self._queue.put(None)
    def __iter__(self):
        return self
    def __next__(self):
        item = self._queue.get()
        if item is None:
            raise StopIteration
        return item
    def size(self):
        return self._queue.qsize()
```

Test send/receive, close/iteration, and timeout behavior.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'Channel(' in solution, "Solution must instantiate Channel"
""",
        solution="""import pytest
import threading

def test_send_receive():
    ch = Channel()
    ch.send("hello")
    assert ch.receive() == "hello"

def test_close_iteration():
    ch = Channel()
    ch.send(1)
    ch.send(2)
    ch.close()
    items = list(ch)
    assert items == [1, 2]

def test_timeout():
    ch = Channel()
    with pytest.raises(queue.Empty):
        ch.receive(timeout=0.01)

def test_size():
    ch = Channel()
    ch.send("a")
    ch.send("b")
    assert ch.size() == 2
""",
        hints=["Use timeout parameter to test empty channel behavior", "Test that close() sends a sentinel value"]
    ))

    tasks.append(_task(
        tid="test_064",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `Graph` class with BFS and DFS:

```python
from collections import deque

class Graph:
    def __init__(self):
        self._adj = {}
    def add_edge(self, u, v):
        self._adj.setdefault(u, []).append(v)
        self._adj.setdefault(v, []).append(u)
    def bfs(self, start):
        visited = set()
        queue = deque([start])
        order = []
        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.add(node)
                order.append(node)
                for neighbor in self._adj.get(node, []):
                    if neighbor not in visited:
                        queue.append(neighbor)
        return order
    def dfs(self, start):
        visited = set()
        order = []
        def _dfs(node):
            if node in visited:
                return
            visited.add(node)
            order.append(node)
            for neighbor in self._adj.get(node, []):
                _dfs(neighbor)
        _dfs(start)
        return order
    def connected(self, u, v):
        return v in self.bfs(u)
```

Test BFS/DFS traversal order, connectivity, and disconnected graphs.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'Graph(' in solution, "Solution must instantiate Graph"
    assert 'bfs' in solution, "Solution must test bfs"
    assert 'dfs' in solution, "Solution must test dfs"
""",
        solution="""def test_bfs_linear():
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    order = g.bfs(1)
    assert order == [1, 2, 3]

def test_dfs_linear():
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    order = g.dfs(1)
    assert order[0] == 1
    assert set(order) == {1, 2, 3}

def test_connected():
    g = Graph()
    g.add_edge("a", "b")
    assert g.connected("a", "b") is True

def test_disconnected():
    g = Graph()
    g.add_edge("a", "b")
    g.add_edge("c", "d")
    assert g.connected("a", "c") is False
""",
        hints=["For BFS, nodes at distance 1 come before distance 2", "DFS can vary but must visit all reachable nodes"]
    ))

    tasks.append(_task(
        tid="test_065",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `ScopeGuard` context manager that provides cleanup:

```python
class ScopeGuard:
    def __init__(self):
        self._cleanups = []
        self._active = True
    def defer(self, func):
        if not self._active:
            raise RuntimeError("Guard already closed")
        self._cleanups.append(func)
    def __enter__(self):
        return self
    def __exit__(self, *args):
        self._active = False
        for cleanup in reversed(self._cleanups):
            cleanup()
    @property
    def active(self):
        return self._active
```

Test defer registration, cleanup execution order, and active state.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'ScopeGuard(' in solution, "Solution must instantiate ScopeGuard"
    assert 'with' in solution, "Solution must use with statement"
""",
        solution="""from unittest.mock import MagicMock

def test_cleanup_called():
    guard = ScopeGuard()
    cleanup = MagicMock()
    with guard:
        guard.defer(cleanup)
    cleanup.assert_called_once()

def test_cleanup_reverse_order():
    order = []
    guard = ScopeGuard()
    with guard:
        guard.defer(lambda: order.append("first"))
        guard.defer(lambda: order.append("second"))
    assert order == ["second", "first"]

def test_defer_after_close():
    guard = ScopeGuard()
    with guard:
        pass
    import pytest
    with pytest.raises(RuntimeError):
        guard.defer(lambda: None)
""",
        hints=["Cleanups execute in LIFO order (reversed)", "Test that defer() raises after guard is closed"]
    ))

    tasks.append(_task(
        tid="test_066",
        category="testing",
        difficulty="hard",
        description="""Write tests for the `ValidatorChain` that composes validators:

```python
class ValidatorChain:
    def __init__(self):
        self._validators = []
    def add(self, validator):
        self._validators.append(validator)
        return self
    def validate(self, value):
        errors = []
        for validator in self._validators:
            result = validator(value)
            if result is not True:
                errors.append(result)
        return errors if errors else True
```

Each validator returns `True` on success or an error string on failure. Test single, multiple, and composition.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'ValidatorChain(' in solution, "Solution must instantiate ValidatorChain"
""",
        solution="""def test_valid():
    chain = ValidatorChain()
    chain.add(lambda v: True if v > 0 else "must be positive")
    assert chain.validate(5) is True

def test_invalid():
    chain = ValidatorChain()
    chain.add(lambda v: True if v > 0 else "must be positive")
    result = chain.validate(-1)
    assert result == ["must be positive"]

def test_multiple_validators():
    chain = ValidatorChain()
    chain.add(lambda v: True if isinstance(v, int) else "not int")
    chain.add(lambda v: True if v > 0 else "not positive")
    assert chain.validate(5) is True
    errors = chain.validate(-1)
    assert "not positive" in errors

def test_multiple_errors():
    chain = ValidatorChain()
    chain.add(lambda v: "err1")
    chain.add(lambda v: "err2")
    result = chain.validate("anything")
    assert result == ["err1", "err2"]
""",
        hints=["Test that validate returns True when all validators pass", "Test that it returns a list of error strings when any fail"]
    ))

    # ── Expert (test_067 – test_070): Complex testing patterns ──────────────

    tasks.append(_task(
        tid="test_067",
        category="testing",
        difficulty="expert",
        description="""Write tests for the `EventStore` that stores and replays events with snapshot support:

```python
import time

class EventStore:
    def __init__(self):
        self._events = []
        self._snapshots = []
    def append(self, event_type, data):
        event = {
            "id": len(self._events) + 1,
            "type": event_type,
            "data": data,
            "timestamp": time.time()
        }
        self._events.append(event)
        return event
    def get_events(self, after_id=0):
        return [e for e in self._events if e["id"] > after_id]
    def snapshot(self, state, version):
        self._snapshots.append({"state": state, "version": version})
    def get_latest_snapshot(self):
        return self._snapshots[-1] if self._snapshots else None
    def rebuild(self, handler):
        snapshot = self.get_latest_snapshot()
        state = snapshot["state"] if snapshot else {}
        start_version = snapshot["version"] if snapshot else 0
        for event in self.get_events(after_id=start_version):
            state = handler(state, event)
        return state
```

Test event appending, querying by ID, snapshots, and rebuild with handler.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'EventStore(' in solution, "Solution must instantiate EventStore"
    assert 'rebuild' in solution, "Solution must test rebuild()"
""",
        solution="""def test_append_and_query():
    store = EventStore()
    e1 = store.append("created", {"name": "A"})
    e2 = store.append("updated", {"name": "B"})
    assert len(store.get_events()) == 2
    assert store.get_events(after_id=1) == [e2]

def test_snapshot():
    store = EventStore()
    store.snapshot({"count": 5}, version=3)
    snap = store.get_latest_snapshot()
    assert snap["state"] == {"count": 5}
    assert snap["version"] == 3

def test_rebuild_with_handler():
    store = EventStore()
    store.append("add", 10)
    store.append("add", 20)

    def handler(state, event):
        if event["type"] == "add":
            return {"total": state.get("total", 0) + event["data"]}
        return state

    result = store.rebuild(handler)
    assert result == {"total": 30}

def test_rebuild_from_snapshot():
    store = EventStore()
    store.snapshot({"total": 10}, version=1)
    store.append("add", 5)

    def handler(state, event):
        return {"total": state.get("total", 0) + event["data"]}

    result = store.rebuild(handler)
    assert result == {"total": 15}
""",
        hints=["Test rebuild starting from a snapshot", "Verify event IDs are sequential"]
    ))

    tasks.append(_task(
        tid="test_068",
        category="testing",
        difficulty="expert",
        description="""Write tests for the `Actor` system with mailbox and message passing:

```python
import threading
import queue

class Actor:
    def __init__(self, name, handler):
        self.name = name
        self._mailbox = queue.Queue()
        self._handler = handler
        self._running = False
        self._thread = None
    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
    def _run(self):
        while self._running:
            try:
                msg = self._mailbox.get(timeout=0.1)
                self._handler(self, msg)
            except queue.Empty:
                continue
    def send(self, message):
        self._mailbox.put(message)
    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=1)
    def mailbox_size(self):
        return self._mailbox.qsize()
```

Test actor creation, message sending, handler invocation, and lifecycle.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 3, f"Expected at least 3 test functions, got {len(func_defs)}"
    assert 'Actor(' in solution, "Solution must instantiate Actor"
    assert 'threading' in solution, "Solution must test threading behavior"
""",
        solution="""import time
import threading
import pytest

def test_actor_processes_messages():
    received = []
    def handler(actor, msg):
        received.append(msg)
    actor = Actor("test", handler)
    actor.start()
    actor.send("hello")
    actor.send("world")
    time.sleep(0.3)
    actor.stop()
    assert "hello" in received
    assert "world" in received

def test_actor_mailbox():
    def handler(actor, msg):
        pass
    actor = Actor("test", handler)
    actor.send("queued")
    assert actor.mailbox_size() == 1

def test_actor_stop():
    def handler(actor, msg):
        time.sleep(0.5)
    actor = Actor("test", handler)
    actor.start()
    actor.stop()
    assert actor._running is False
""",
        hints=["Use time.sleep to allow actor thread to process messages", "Test that stop() terminates the actor loop"]
    ))

    tasks.append(_task(
        tid="test_069",
        category="testing",
        difficulty="expert",
        description="""Write tests for the `PluginManager` that loads and executes plugins:

```python
import importlib
import sys
from unittest.mock import MagicMock

class PluginManager:
    def __init__(self):
        self._plugins = {}
        self._hooks = {}
    def register(self, name, plugin):
        self._plugins[name] = plugin
        for hook_name in getattr(plugin, "hooks", []):
            self._hooks.setdefault(hook_name, []).append(plugin)
    def unregister(self, name):
        plugin = self._plugins.pop(name, None)
        if plugin:
            for hook_name in getattr(plugin, "hooks", []):
                if hook_name in self._hooks:
                    self._hooks[hook_name] = [p for p in self._hooks[hook_name] if p != plugin]
    def get_hook(self, hook_name):
        return self._hooks.get(hook_name, [])
    def execute_hook(self, hook_name, *args, **kwargs):
        results = []
        for plugin in self.get_hook(hook_name):
            method = getattr(plugin, hook_name, None)
            if method:
                results.append(method(*args, **kwargs))
        return results
```

Test plugin registration, hook discovery, execution, and unregistration.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'PluginManager(' in solution, "Solution must instantiate PluginManager"
    assert 'register' in solution, "Solution must test register"
    assert 'execute_hook' in solution, "Solution must test execute_hook"
""",
        solution="""class MyPlugin:
    hooks = ["on_start", "on_stop"]
    def on_start(self):
        return "started"
    def on_stop(self):
        return "stopped"

class AnotherPlugin:
    hooks = ["on_start"]
    def on_start(self):
        return "another started"

def test_register_and_hook():
    pm = PluginManager()
    pm.register("my", MyPlugin())
    assert len(pm.get_hook("on_start")) == 1

def test_execute_hook():
    pm = PluginManager()
    pm.register("my", MyPlugin())
    results = pm.execute_hook("on_start")
    assert results == ["started"]

def test_multiple_plugins_same_hook():
    pm = PluginManager()
    pm.register("a", MyPlugin())
    pm.register("b", AnotherPlugin())
    results = pm.execute_hook("on_start")
    assert len(results) == 2

def test_unregister():
    pm = PluginManager()
    pm.register("my", MyPlugin())
    pm.unregister("my")
    assert pm.get_hook("on_start") == []
""",
        hints=["Test that unregister cleans up both plugins and hooks", "Verify execute_hook returns results from all registered plugins"]
    ))

    tasks.append(_task(
        tid="test_070",
        category="testing",
        difficulty="expert",
        description="""Write tests for the `SagaOrchestrator` that manages multi-step sagas with compensation:

```python
class SagaStep:
    def __init__(self, name, action, compensation):
        self.name = name
        self.action = action
        self.compensation = compensation

class SagaOrchestrator:
    def __init__(self):
        self._steps = []
        self._log = []
    def add_step(self, step):
        self._steps.append(step)
        return self
    def execute(self):
        completed = []
        try:
            for step in self._steps:
                step.action()
                completed.append(step)
                self._log.append(("completed", step.name))
        except Exception as e:
            self._log.append(("failed", str(e)))
            for step in reversed(completed):
                try:
                    step.compensation()
                    self._log.append(("compensated", step.name))
                except Exception as ce:
                    self._log.append(("compensation_failed", step.name, str(ce)))
            raise
        self._log.append(("saga_complete",))
        return self._log
    def get_log(self):
        return list(self._log)
```

Test successful saga, failure with compensation, compensation failure, and log tracking.""",
        starter_code="",
        test_code="""import ast

def check(solution):
    tree = ast.parse(solution)
    func_defs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    assert len(func_defs) >= 4, f"Expected at least 4 test functions, got {len(func_defs)}"
    assert 'SagaOrchestrator(' in solution, "Solution must instantiate SagaOrchestrator"
    assert 'SagaStep(' in solution, "Solution must create SagaStep instances"
    assert 'compensation' in solution.lower() or 'compensat' in solution.lower(), "Solution must test compensation"
""",
        solution="""import pytest

def test_successful_saga():
    orch = SagaOrchestrator()
    orch.add_step(SagaStep("s1", lambda: None, lambda: None))
    orch.add_step(SagaStep("s2", lambda: None, lambda: None))
    log = orch.execute()
    assert ("saga_complete",) in log
    assert log[0] == ("completed", "s1")

def test_failure_triggers_compensation():
    orch = SagaOrchestrator()
    comp_called = []
    orch.add_step(SagaStep("s1", lambda: None, lambda: comp_called.append("s1")))
    orch.add_step(SagaStep("s2", lambda: (_ for _ in ()).throw(RuntimeError("fail")), lambda: None))
    with pytest.raises(RuntimeError):
        orch.execute()
    assert "s1" in comp_called

def test_compensation_failure():
    orch = SagaOrchestrator()
    orch.add_step(SagaStep("s1", lambda: None, lambda: (_ for _ in ()).throw(RuntimeError("comp fail"))))
    orch.add_step(SagaStep("s2", lambda: (_ for _ in ()).throw(RuntimeError("fail")), lambda: None))
    with pytest.raises(RuntimeError):
        orch.execute()
    log = orch.get_log()
    assert any("compensation_failed" in str(entry) for entry in log)

def test_log_tracking():
    orch = SagaOrchestrator()
    orch.add_step(SagaStep("s1", lambda: None, lambda: None))
    log = orch.execute()
    assert log == [("completed", "s1"), ("saga_complete",)]
""",
        hints=["Use generator expression with throw to simulate exceptions inline", "Verify log entries in order"]
    ))

    return tasks
