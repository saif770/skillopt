import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ── EASY: 15 tasks ──────────────────────────────────────────────

    tasks.append(_task(
        "refactor_001", "refactoring", "easy",
        description=(
            "The function below validates user data but has repeated checks for None/empty strings.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def validate_user(name, email, phone):\n"
            "    errors = []\n"
            "    if name is None or name == '':\n"
            "        errors.append('Name is required')\n"
            "    if email is None or email == '':\n"
            "        errors.append('Email is required')\n"
            "    if phone is None or phone == '':\n"
            "        errors.append('Phone is required')\n"
            "    if '@' not in (email or ''):\n"
            "        errors.append('Invalid email')\n"
            "    return errors\n"
            "```\n"

            "Refactor to eliminate the repeated None/empty check pattern.\n"
        ),
        test_code=(
            "assert validate_user('Alice', 'a@b.com', '555') == []\n"
            "assert validate_user(None, 'a@b.com', '555') == ['Name is required']\n"
            "assert validate_user('Alice', None, '555') == ['Email is required']\n"
            "assert validate_user('Alice', 'a@b.com', None) == ['Phone is required']\n"
            "assert validate_user('', 'a@b.com', '555') == ['Name is required']\n"
            "assert validate_user('Alice', 'bad', '555') == ['Invalid email']\n"
        ),
        solution=(
            "def validate_user(name, email, phone):\n"
            "    errors = []\n"
            "    fields = {'Name': name, 'Email': email, 'Phone': phone}\n"
            "    for label, value in fields.items():\n"
            "        if value is None or value == '':\n"
            "            errors.append(f'{label} is required')\n"
            "    if email and '@' not in email:\n"
            "        errors.append('Invalid email')\n"
            "    return errors\n"
        ),
        hints=['Use a loop over a dict mapping labels to values.', 'Keep the email check as a special case outside the loop.'],
    ))

    tasks.append(_task(
        "refactor_002", "refactoring", "easy",
        description=(
            "Build a formatted address string without repeated += concatenation.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def format_address(street, city, state, zipcode):\n"
            "    result = ''\n"
            "    if street: result += street + '\n'\n"
            "    if city: result += city + ', '\n"
            "    if state: result += state + ' '\n"
            "    if zipcode: result += zipcode\n"
            "    return result.strip()\n"
            "```\n"

            "Refactor to build parts in a list and join them.\n"
        ),
        test_code=(
            "assert format_address('123 Main', 'Springfield', 'IL', '62704') == '123 Main, Springfield, IL 62704'\n"
            "assert format_address('', 'Springfield', 'IL', '62704') == 'Springfield, IL 62704'\n"
            "assert format_address('123 Main', '', '', '') == '123 Main'\n"
            "assert format_address('', '', '', '') == ''\n"
        ),
        solution=(
            "def format_address(street, city, state, zipcode):\n"
            "    parts = [p for p in [street, city, state, zipcode] if p]\n"
            "    if not parts: return ''\n"
            "    if len(parts) == 1: return parts[0]\n"
            "    return ', '.join(parts[:-1]) + ' ' + parts[-1]\n"
        ),
        hints=['Collect non-empty parts in a list, then join them.'],
    ))

    tasks.append(_task(
        "refactor_003", "refactoring", "easy",
        description=(
            "Three functions read files with identical open/read/close boilerplate.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def read_config(path):\n"
            "    f = open(path)\n"
            "    data = f.read()\n"
            "    f.close()\n"
            "    return parse_config(data)\n"

            "def read_log(path):\n"
            "    f = open(path)\n"
            "    data = f.read()\n"
            "    f.close()\n"
            "    return parse_log(data)\n"

            "def read_csv(path):\n"
            "    f = open(path)\n"
            "    data = f.read()\n"
            "    f.close()\n"
            "    return parse_csv(data)\n"
            "```\n"

            "Extract a helper and use it in all three functions.\n"
        ),
        test_code=(
            "import tempfile, os\n"
            "def parse_config(d): return {'key': d.strip()}\n"
            "def parse_log(d): return [l.strip() for l in d.splitlines()]\n"
            "def parse_csv(d): return d.split(',')\n"
            "with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:\n"
            "    f.write('hello')\n"
            "    tmppath = f.name\n"
            "assert read_config(tmppath) == {'key': 'hello'}\n"
            "assert read_log(tmppath) == ['hello']\n"
            "assert read_csv(tmppath) == ['hello']\n"
            "os.unlink(tmppath)\n"
        ),
        solution=(
            "def _read_file(path):\n"
            "    with open(path) as f:\n"
            "        return f.read()\n"

            "def read_config(path):\n"
            "    return parse_config(_read_file(path))\n"

            "def read_log(path):\n"
            "    return parse_log(_read_file(path))\n"

            "def read_csv(path):\n"
            "    return parse_csv(_read_file(path))\n"
        ),
        hints=['Create a _read_file helper that opens, reads, and returns.', 'Use a with-statement for proper resource management.'],
    ))

    tasks.append(_task(
        "refactor_004", "refactoring", "easy",
        description=(
            "Map day-of-week number to name using an if/elif chain.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def day_name(num):\n"
            "    if num == 1: return 'Monday'\n"
            "    elif num == 2: return 'Tuesday'\n"
            "    elif num == 3: return 'Wednesday'\n"
            "    elif num == 4: return 'Thursday'\n"
            "    elif num == 5: return 'Friday'\n"
            "    elif num == 6: return 'Saturday'\n"
            "    elif num == 7: return 'Sunday'\n"
            "    else: return 'Invalid'\n"
            "```\n"

            "Replace with a dictionary lookup.\n"
        ),
        test_code=(
            "assert day_name(1) == 'Monday'\n"
            "assert day_name(5) == 'Friday'\n"
            "assert day_name(7) == 'Sunday'\n"
            "assert day_name(0) == 'Invalid'\n"
            "assert day_name(8) == 'Invalid'\n"
        ),
        solution=(
            "def day_name(num):\n"
            "    days = {1: 'Monday', 2: 'Tuesday', 3: 'Wednesday',\n"
            "            4: 'Thursday', 5: 'Friday', 6: 'Saturday', 7: 'Sunday'}\n"
            "    return days.get(num, 'Invalid')\n"
        ),
        hints=['Define a dict mapping int to str.', 'Use dict.get() with a default value.'],
    ))

    tasks.append(_task(
        "refactor_005", "refactoring", "easy",
        description=(
            "A pricing function uses deeply nested ternary expressions.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def calculate_price(quantity, is_member, is_bulk):\n"
            "    price = 10.0 if quantity < 10 else 8.0 if quantity < 50 else 6.0\n"
            "    discount = 0.2 if is_member else 0.1 if is_bulk else 0.0\n"
            "    return round(quantity * price * (1 - discount), 2)\n"
            "```\n"

            "Refactor for clarity using if statements.\n"
        ),
        test_code=(
            "assert calculate_price(5, True, False) == 40.0\n"
            "assert calculate_price(5, False, False) == 50.0\n"
            "assert calculate_price(5, False, True) == 45.0\n"
            "assert calculate_price(20, True, False) == 128.0\n"
            "assert calculate_price(60, False, False) == 360.0\n"
            "assert calculate_price(60, True, True) == 288.0\n"
        ),
        solution=(
            "def calculate_price(quantity, is_member, is_bulk):\n"
            "    if quantity < 10:\n"
            "        price = 10.0\n"
            "    elif quantity < 50:\n"
            "        price = 8.0\n"
            "    else:\n"
            "        price = 6.0\n"
            "    if is_member:\n"
            "        discount = 0.2\n"
            "    elif is_bulk:\n"
            "        discount = 0.1\n"
            "    else:\n"
            "        discount = 0.0\n"
            "    return round(quantity * price * (1 - discount), 2)\n"
        ),
        hints=['Expand each ternary into explicit if/elif/else.'],
    ))

    tasks.append(_task(
        "refactor_006", "refactoring", "easy",
        description=(
            "The function contains unused variables and unreachable code.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def process_items(items):\n"
            "    results = []\n"
            "    total = 0\n"
            "    count = 0\n"
            "    unused_var = 'hello'\n"
            "    for item in items:\n"
            "        if item > 0:\n"
            "            results.append(item * 2)\n"
            "        if item < 0:\n"
            "            pass\n"
            "        total += item\n"
            "        count += 1\n"
            "    if True:\n"
            "        return results\n"
            "    else:\n"
            "        return []\n"
            "```\n"

            "Remove dead code while preserving behavior.\n"
        ),
        test_code=(
            "assert process_items([1, 2, 3]) == [2, 4, 6]\n"
            "assert process_items([-1, 0, 1]) == [2]\n"
            "assert process_items([]) == []\n"
            "assert process_items([-5, -3]) == []\n"
        ),
        solution=(
            "def process_items(items):\n"
            "    results = []\n"
            "    for item in items:\n"
            "        if item > 0:\n"
            "            results.append(item * 2)\n"
            "    return results\n"
        ),
        hints=["Remove the unused 'total', 'count', 'unused_var'.", "Remove the 'if True' and the unreachable else branch."],
    ))

    tasks.append(_task(
        "refactor_007", "refactoring", "easy",
        description=(
            "Count word frequencies with manual key-existence checks.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def word_counts(text):\n"
            "    counts = {}\n"
            "    for word in text.lower().split():\n"
            "        if word in counts:\n"
            "            counts[word] += 1\n"
            "        else:\n"
            "            counts[word] = 1\n"
            "    return counts\n"
            "```\n"

            "Refactor using collections.Counter.\n"
        ),
        test_code=(
            "assert word_counts('hello hello world') == {'hello': 2, 'world': 1}\n"
            "assert word_counts('a a a') == {'a': 3}\n"
            "assert word_counts('') == {}\n"
            "assert word_counts('Hi hi HI') == {'hi': 3}\n"
        ),
        solution=(
            "from collections import Counter\n"

            "def word_counts(text):\n"
            "    return dict(Counter(text.lower().split()))\n"
        ),
        hints=['Counter does this in one line.', 'Convert back to dict if the return type matters.'],
    ))

    tasks.append(_task(
        "refactor_008", "refactoring", "easy",
        description=(
            "The function tracks an index variable manually alongside a for loop.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def find_all_uppercase(words):\n"
            "    result = []\n"
            "    i = 0\n"
            "    for word in words:\n"
            "        if word[0].isupper():\n"
            "            result.append((i, word))\n"
            "        i += 1\n"
            "    return result\n"
            "```\n"

            "Use enumerate() to simplify.\n"
        ),
        test_code=(
            "assert find_all_uppercase(['Hello', 'world', 'Foo']) == [(0, 'Hello'), (2, 'Foo')]\n"
            "assert find_all_uppercase(['a', 'b', 'c']) == []\n"
            "assert find_all_uppercase(['X', 'Y', 'Z']) == [(0, 'X'), (1, 'Y'), (2, 'Z')]\n"
            "assert find_all_uppercase([]) == []\n"
        ),
        solution=(
            "def find_all_uppercase(words):\n"
            "    return [(i, word) for i, word in enumerate(words) if word[0].isupper()]\n"
        ),
        hints=['Replace manual index with enumerate(words).', 'You can further simplify with a list comprehension.'],
    ))

    tasks.append(_task(
        "refactor_009", "refactoring", "easy",
        description=(
            "A function has multiple return statements that all return a boolean.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def is_valid_age(age):\n"
            "    if age < 0: return False\n"
            "    if age > 150: return False\n"
            "    if age == 0: return False\n"
            "    if age % 1 != 0: return False\n"
            "    return True\n"
            "```\n"

            "Consolidate into a single boolean expression.\n"
        ),
        test_code=(
            "assert is_valid_age(25) is True\n"
            "assert is_valid_age(-1) is False\n"
            "assert is_valid_age(151) is False\n"
            "assert is_valid_age(0) is False\n"
            "assert is_valid_age(3.5) is False\n"
            "assert is_valid_age(1) is True\n"
            "assert is_valid_age(150) is True\n"
        ),
        solution=(
            "def is_valid_age(age):\n"
            "    return isinstance(age, int) and 0 < age <= 150\n"
        ),
        hints=['Combine all conditions into one return statement.', 'Use isinstance to handle the float check.'],
    ))

    tasks.append(_task(
        "refactor_010", "refactoring", "easy",
        description=(
            "Extract even numbers into a new list using a loop.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def evens(numbers):\n"
            "    result = []\n"
            "    for n in numbers:\n"
            "        if n % 2 == 0:\n"
            "            result.append(n)\n"
            "    return result\n"
            "```\n"

            "Refactor to a list comprehension.\n"
        ),
        test_code=(
            "assert evens([1, 2, 3, 4, 5]) == [2, 4]\n"
            "assert evens([2, 4, 6]) == [2, 4, 6]\n"
            "assert evens([1, 3, 5]) == []\n"
            "assert evens([]) == []\n"
        ),
        solution=(
            "def evens(numbers):\n"
            "    return [n for n in numbers if n % 2 == 0]\n"
        ),
        hints=['Directly translate the loop + filter into a comprehension.'],
    ))

    tasks.append(_task(
        "refactor_011", "refactoring", "easy",
        description=(
            "Multiple functions check if a string starts with a prefix using slicing.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def is_log_line(line): return line[:4] == 'LOG:'\n"
            "def is_error_line(line): return line[:6] == 'ERROR:'\n"
            "def is_debug_line(line): return line[:6] == 'DEBUG:'\n"
            "```\n"

            "Refactor all three to use str.startswith().\n"
        ),
        test_code=(
            "assert is_log_line('LOG: something') is True\n"
            "assert is_log_line('ERR: something') is False\n"
            "assert is_error_line('ERROR: bad') is True\n"
            "assert is_error_line('INFO: bad') is False\n"
            "assert is_debug_line('DEBUG: info') is True\n"
            "assert is_debug_line('WARN: info') is False\n"
        ),
        solution=(
            "def is_log_line(line): return line.startswith('LOG:')\n"

            "def is_error_line(line): return line.startswith('ERROR:')\n"

            "def is_debug_line(line): return line.startswith('DEBUG:')\n"
        ),
        hints=['str.startswith() is clearer and handles edge cases better.'],
    ))

    tasks.append(_task(
        "refactor_012", "refactoring", "easy",
        description=(
            "Pair up names and scores by index using a manual while loop.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def pair_scores(names, scores):\n"
            "    result = []\n"
            "    i = 0\n"
            "    while i < len(names):\n"
            "        result.append((names[i], scores[i]))\n"
            "        i += 1\n"
            "    return result\n"
            "```\n"

            "Use zip() instead.\n"
        ),
        test_code=(
            "assert pair_scores(['A', 'B'], [10, 20]) == [('A', 10), ('B', 20)]\n"
            "assert pair_scores([], []) == []\n"
            "assert pair_scores(['X'], [99]) == [('X', 99)]\n"
        ),
        solution=(
            "def pair_scores(names, scores):\n"
            "    return list(zip(names, scores))\n"
        ),
        hints=['zip pairs elements by index.'],
    ))

    tasks.append(_task(
        "refactor_013", "refactoring", "easy",
        description=(
            "Functions that return True/False based on a condition using if/else.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def is_positive(n):\n"
            "    if n > 0: return True\n"
            "    else: return False\n"

            "def is_even(n):\n"
            "    if n % 2 == 0: return True\n"
            "    else: return False\n"
            "```\n"

            "Simplify each to return the expression directly.\n"
        ),
        test_code=(
            "assert is_positive(5) is True\n"
            "assert is_positive(-1) is False\n"
            "assert is_positive(0) is False\n"
            "assert is_even(4) is True\n"
            "assert is_even(3) is False\n"
        ),
        solution=(
            "def is_positive(n): return n > 0\n"

            "def is_even(n): return n % 2 == 0\n"
        ),
        hints=['Return the boolean expression directly.'],
    ))

    tasks.append(_task(
        "refactor_014", "refactoring", "easy",
        description=(
            "Check if a character is a vowel using if/elif chain.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def is_vowel(ch):\n"
            "    ch = ch.lower()\n"
            "    if ch == 'a': return True\n"
            "    elif ch == 'e': return True\n"
            "    elif ch == 'i': return True\n"
            "    elif ch == 'o': return True\n"
            "    elif ch == 'u': return True\n"
            "    else: return False\n"
            "```\n"

            "Replace with a set membership check.\n"
        ),
        test_code=(
            "assert is_vowel('a') is True\n"
            "assert is_vowel('E') is True\n"
            "assert is_vowel('z') is False\n"
            "assert is_vowel('U') is True\n"
            "assert is_vowel('b') is False\n"
        ),
        solution=(
            "def is_vowel(ch):\n"
            "    return ch.lower() in {'a', 'e', 'i', 'o', 'u'}\n"
        ),
        hints=["Use 'in' with a set of vowel characters."],
    ))

    tasks.append(_task(
        "refactor_015", "refactoring", "easy",
        description=(
            "Build all pairs from two lists using nested for loops.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def all_pairs(a, b):\n"
            "    result = []\n"
            "    for i in range(len(a)):\n"
            "        for j in range(len(b)):\n"
            "            result.append((a[i], b[j]))\n"
            "    return result\n"
            "```\n"

            "Refactor using a nested comprehension.\n"
        ),
        test_code=(
            "assert all_pairs([1, 2], ['a', 'b']) == [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]\n"
            "assert all_pairs([], [1]) == []\n"
            "assert all_pairs([1], []) == []\n"
        ),
        solution=(
            "def all_pairs(a, b):\n"
            "    return [(x, y) for x in a for y in b]\n"
        ),
        hints=['Nested comprehension directly replaces nested index loops.'],
    ))

    # ── MEDIUM: 35 tasks ─────────────────────────────────────────

    tasks.append(_task(
        "refactor_016", "refactoring", "medium",
        description=(
            "A single function does parsing, validation, and formatting of log lines.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def process_log(raw):\n"
            "    lines = raw.strip().split('\n')\n"
            "    results = []\n"
            "    for line in lines:\n"
            "        parts = line.split(' | ')\n"
            "        if len(parts) != 3: continue\n"
            "        ts, level, msg = parts\n"
            "        if level not in ('INFO', 'WARN', 'ERROR'): continue\n"
            "        formatted = f'[{ts}] ({level}) {msg}'\n"
            "        results.append(formatted)\n"
            "    return '\n'.join(results)\n"
            "```\n"

            "Break into three small functions: parse, validate, format.\n"
        ),
        test_code=(
            "raw = '2024-01-01 12:00 | INFO | started\\n2024-01-01 12:01 | BOGUS | skip\\n2024-01-01 12:02 | ERROR | failed'\n"
            "expected = '[2024-01-01 12:00] (INFO) started\\n[2024-01-01 12:02] (ERROR) failed'\n"
            "assert process_log(raw) == expected\n"
            "assert process_log('') == ''\n"
        ),
        solution=(
            "def _parse_line(line):\n"
            "    parts = line.split(' | ')\n"
            "    return parts if len(parts) == 3 else None\n"

            "def _validate_level(parts):\n"
            "    return parts[1] in ('INFO', 'WARN', 'ERROR')\n"

            "def _format_line(parts):\n"
            "    ts, level, msg = parts\n"
            "    return f'[{ts}] ({level}) {msg}'\n"

            "def process_log(raw):\n"
            "    results = []\n"
            "    for line in raw.strip().split('\\n'):\n"
            "        parsed = _parse_line(line)\n"
            "        if parsed and _validate_level(parsed):\n"
            "            results.append(_format_line(parsed))\n"
            "    return '\\n'.join(results)\n"
        ),
        hints=['Each helper should do exactly one thing.', 'The main function orchestrates the pipeline.'],
    ))

    tasks.append(_task(
        "refactor_017", "refactoring", "medium",
        description=(
            "Deeply nested conditionals make the main logic hard to find.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def calculate_discount(amount, is_member, coupon):\n"
            "    result = amount\n"
            "    if amount > 0:\n"
            "        if is_member:\n"
            "            if coupon: result = amount * 0.7\n"
            "            else: result = amount * 0.8\n"
            "        else:\n"
            "            if coupon: result = amount * 0.9\n"
            "            else: result = amount\n"
            "    return result\n"
            "```\n"

            "Refactor with guard clauses.\n"
        ),
        test_code=(
            "assert calculate_discount(100, True, True) == 70.0\n"
            "assert calculate_discount(100, True, False) == 80.0\n"
            "assert calculate_discount(100, False, True) == 90.0\n"
            "assert calculate_discount(100, False, False) == 100\n"
            "assert calculate_discount(0, True, True) == 0\n"
        ),
        solution=(
            "def calculate_discount(amount, is_member, coupon):\n"
            "    if amount <= 0: return amount\n"
            "    if is_member and coupon: return amount * 0.7\n"
            "    if is_member: return amount * 0.8\n"
            "    if coupon: return amount * 0.9\n"
            "    return amount\n"
        ),
        hints=['Return early when amount <= 0.', 'Check the most specific combination first.'],
    ))

    tasks.append(_task(
        "refactor_018", "refactoring", "medium",
        description=(
            "Database connection is opened and closed manually with try/finally.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def fetch_users():\n"
            "    conn = None\n"
            "    try:\n"
            "        conn = create_connection()\n"
            "        cursor = conn.execute('SELECT * FROM users')\n"
            "        return cursor.fetchall()\n"
            "    finally:\n"
            "        if conn: conn.close()\n"

            "def fetch_orders():\n"
            "    conn = None\n"
            "    try:\n"
            "        conn = create_connection()\n"
            "        cursor = conn.execute('SELECT * FROM orders')\n"
            "        return cursor.fetchall()\n"
            "    finally:\n"
            "        if conn: conn.close()\n"
            "```\n"

            "Create a context manager and use it in both functions.\n"
        ),
        test_code=(
            "class FakeConn:\n"
            "    def __init__(self): self.closed = False\n"
            "    def execute(self, q): return self\n"
            "    def fetchall(self): return [('row',)]\n"
            "    def close(self): self.closed = True\n"
            "create_connection = lambda: FakeConn()\n"
            "assert fetch_users() == [('row',)]\n"
            "assert fetch_orders() == [('row',)]\n"
        ),
        solution=(
            "from contextlib import contextmanager\n"

            "@contextmanager\n"
            "def db_connection():\n"
            "    conn = create_connection()\n"
            "    try:\n"
            "        yield conn\n"
            "    finally:\n"
            "        conn.close()\n"

            "def fetch_users():\n"
            "    with db_connection() as conn:\n"
            "        return conn.execute('SELECT * FROM users').fetchall()\n"

            "def fetch_orders():\n"
            "    with db_connection() as conn:\n"
            "        return conn.execute('SELECT * FROM orders').fetchall()\n"
        ),
        hints=['Use contextlib.contextmanager.', 'The with-statement ensures the connection always closes.'],
    ))

    tasks.append(_task(
        "refactor_019", "refactoring", "medium",
        description=(
            "A data-holding class with boilerplate __init__ and __repr__.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class Point:\n"
            "    def __init__(self, x, y, z):\n"
            "        self.x = x; self.y = y; self.z = z\n"
            "    def __repr__(self):\n"
            "        return f'Point(x={self.x}, y={self.y}, z={self.z})'\n"
            "    def __eq__(self, other):\n"
            "        return self.x == other.x and self.y == other.y and self.z == other.z\n"
            "    def distance_to(self, other):\n"
            "        return ((self.x-other.x)**2 + (self.y-other.y)**2 + (self.z-other.z)**2) ** 0.5\n"
            "```\n"

            "Convert to a dataclass.\n"
        ),
        test_code=(
            "p1 = Point(1, 2, 3)\n"
            "p2 = Point(4, 5, 6)\n"
            "assert p1 == Point(1, 2, 3)\n"
            "assert p1 != p2\n"
            "assert 'x=1' in repr(p1)\n"
            "assert abs(p1.distance_to(p2) - 5.196152422706632) < 1e-9\n"
        ),
        solution=(
            "from dataclasses import dataclass\n"
            "import math\n"

            "@dataclass\n"
            "class Point:\n"
            "    x: float\n"
            "    y: float\n"
            "    z: float\n"

            "    def distance_to(self, other):\n"
            "        return math.sqrt(\n"
            "            (self.x - other.x) ** 2\n"
            "            + (self.y - other.y) ** 2\n"
            "            + (self.z - other.z) ** 2\n"
            "        )\n"
        ),
        hints=['@dataclass generates __init__, __repr__, __eq__ automatically.', 'Keep the custom method (distance_to) as is.'],
    ))

    tasks.append(_task(
        "refactor_020", "refactoring", "medium",
        description=(
            "A function uses a large if/elif to handle different payment types.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def process_payment(method, amount):\n"
            "    if method == 'credit_card':\n"
            "        fee = amount * 0.029 + 0.30\n"
            "        return {'method': method, 'amount': amount, 'fee': round(fee, 2)}\n"
            "    elif method == 'paypal':\n"
            "        fee = amount * 0.034 + 0.30\n"
            "        return {'method': method, 'amount': amount, 'fee': round(fee, 2)}\n"
            "    elif method == 'bank_transfer':\n"
            "        fee = min(amount * 0.01, 5.0)\n"
            "        return {'method': method, 'amount': amount, 'fee': round(fee, 2)}\n"
            "    else:\n"
            "        raise ValueError(f'Unknown method: {method}')\n"
            "```\n"

            "Refactor using a strategy dictionary.\n"
        ),
        test_code=(
            "assert process_payment('credit_card', 100)['fee'] == 3.2\n"
            "assert process_payment('paypal', 100)['fee'] == 3.7\n"
            "assert process_payment('bank_transfer', 100)['fee'] == 1.0\n"
            "assert process_payment('bank_transfer', 1000)['fee'] == 5.0\n"
            "try:\n"
            "    process_payment('bitcoin', 100)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
        solution=(
            "def _cc_fee(a): return round(a * 0.029 + 0.30, 2)\n"
            "def _paypal_fee(a): return round(a * 0.034 + 0.30, 2)\n"
            "def _bank_fee(a): return round(min(a * 0.01, 5.0), 2)\n"

            "_STRATEGIES = {'credit_card': _cc_fee, 'paypal': _paypal_fee, 'bank_transfer': _bank_fee}\n"

            "def process_payment(method, amount):\n"
            "    fee_fn = _STRATEGIES.get(method)\n"
            "    if fee_fn is None:\n"
            "        raise ValueError(f'Unknown method: {method}')\n"
            "    return {'method': method, 'amount': amount, 'fee': fee_fn(amount)}\n"
        ),
        hints=['Define a fee function for each method.', 'Store them in a dict and look up by method name.'],
    ))

    tasks.append(_task(
        "refactor_021", "refactoring", "medium",
        description=(
            "A function collects all matching items into a list, but the caller only iterates once.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def large_even_numbers(n):\n"
            "    result = []\n"
            "    for i in range(n):\n"
            "        if i % 2 == 0 and i > 1000:\n"
            "            result.append(i)\n"
            "    return result\n"
            "```\n"

            "Refactor to yield values lazily with a generator.\n"
        ),
        test_code=(
            "gen = large_even_numbers(1010)\n"
            "assert list(gen) == list(range(1002, 1010, 2))\n"
            "gen = large_even_numbers(1001)\n"
            "assert list(gen) == []\n"
        ),
        solution=(
            "def large_even_numbers(n):\n"
            "    for i in range(n):\n"
            "        if i % 2 == 0 and i > 1000:\n"
            "            yield i\n"
        ),
        hints=["Replace 'return result' with 'yield' and remove the list."],
    ))

    tasks.append(_task(
        "refactor_022", "refactoring", "medium",
        description=(
            "Multiple functions have identical retry loops.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def fetch_data(url):\n"
            "    for attempt in range(3):\n"
            "        try:\n"
            "            return _http_get(url)\n"
            "        except Exception:\n"
            "            if attempt == 2: raise\n"

            "def send_request(url, payload):\n"
            "    for attempt in range(3):\n"
            "        try:\n"
            "            return _http_post(url, payload)\n"
            "        except Exception:\n"
            "            if attempt == 2: raise\n"
            "```\n"

            "Extract the retry logic into a decorator.\n"
        ),
        test_code=(
            "call_count = 0\n"
            "def flaky():\n"
            "    global call_count\n"
            "    call_count += 1\n"
            "    if call_count < 3: raise ConnectionError('transient')\n"
            "    return 'ok'\n"

            "@retry(3)\n"
            "def decorated(): return flaky()\n"

            "assert decorated() == 'ok'\n"
            "assert call_count == 3\n"
        ),
        solution=(
            "import functools\n"

            "def retry(max_attempts=3):\n"
            "    def decorator(fn):\n"
            "        @functools.wraps(fn)\n"
            "        def wrapper(*args, **kwargs):\n"
            "            for attempt in range(max_attempts):\n"
            "                try:\n"
            "                    return fn(*args, **kwargs)\n"
            "                except Exception:\n"
            "                    if attempt == max_attempts - 1: raise\n"
            "        return wrapper\n"
            "    return decorator\n"
        ),
        hints=['Define retry(max_attempts) that returns a decorator.', 'The wrapper does the for/try/except loop.'],
    ))

    tasks.append(_task(
        "refactor_023", "refactoring", "medium",
        description=(
            "Build a matrix transpose with nested loops.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def transpose(matrix):\n"
            "    rows, cols = len(matrix), len(matrix[0])\n"
            "    result = []\n"
            "    for c in range(cols):\n"
            "        new_row = []\n"
            "        for r in range(rows):\n"
            "            new_row.append(matrix[r][c])\n"
            "        result.append(new_row)\n"
            "    return result\n"
            "```\n"

            "Rewrite using zip.\n"
        ),
        test_code=(
            "assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]\n"
            "assert transpose([[1], [2], [3]]) == [[1, 2, 3]]\n"
            "assert transpose([[1, 2]]) == [[1], [2]]\n"
        ),
        solution=(
            "def transpose(matrix):\n"
            "    return [list(row) for row in zip(*matrix)]\n"
        ),
        hints=['zip(*matrix) unpacks rows and zips columns.'],
    ))

    tasks.append(_task(
        "refactor_024", "refactoring", "medium",
        description=(
            "A text editor uses a giant if/elif for commands.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class Editor:\n"
            "    def __init__(self):\n"
            "        self.text = ''; self.history = []\n"
            "    def execute(self, command):\n"
            "        if command.startswith('insert '):\n"
            "            self.history.append(self.text); self.text += command[7:]\n"
            "        elif command == 'undo':\n"
            "            if self.history: self.text = self.history.pop()\n"
            "        elif command.startswith('replace '):\n"
            "            old, new = command[8:].split('->')\n"
            "            self.history.append(self.text)\n"
            "            self.text = self.text.replace(old, new)\n"
            "```\n"

            "Refactor using command objects.\n"
        ),
        test_code=(
            "e = Editor()\n"
            "e.execute('insert hello')\n"
            "assert e.text == 'hello'\n"
            "e.execute('insert world')\n"
            "assert e.text == 'helloworld'\n"
            "e.execute('undo')\n"
            "assert e.text == 'hello'\n"
            "e.execute('insert space')\n"
            "e.execute('replace space-> SWAP')\n"
            "assert e.text == 'hello SWAP'\n"
            "e.execute('undo')\n"
            "assert e.text == 'hellospace'\n"
        ),
        solution=(
            "class InsertCommand:\n"
            "    def __init__(self, text): self.payload = text\n"
            "    def execute(self, editor):\n"
            "        editor.history.append(editor.text); editor.text += self.payload\n"
            "    def undo(self, editor): editor.text = editor.history.pop()\n"

            "class ReplaceCommand:\n"
            "    def __init__(self, old, new): self.old = old; self.new = new\n"
            "    def execute(self, editor):\n"
            "        editor.history.append(editor.text)\n"
            "        editor.text = editor.text.replace(self.old, self.new)\n"
            "    def undo(self, editor): editor.text = editor.history.pop()\n"

            "class Editor:\n"
            "    def __init__(self): self.text = ''; self.history = []\n"
            "    def execute(self, command):\n"
            "        if command.startswith('insert '):\n"
            "            InsertCommand(command[7:]).execute(self)\n"
            "        elif command == 'undo':\n"
            "            if self.history: self.text = self.history.pop()\n"
            "        elif command.startswith('replace '):\n"
            "            old, new = command[8:].split('->')\n"
            "            ReplaceCommand(old.strip(), new).execute(self)\n"
        ),
        hints=['Each command type becomes its own class with execute/undo.', 'The editor delegates to the command object.'],
    ))

    tasks.append(_task(
        "refactor_025", "refactoring", "medium",
        description=(
            "A function returns a plain tuple and callers access by index.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def parse_name(full_name):\n"
            "    parts = full_name.strip().split()\n"
            "    if len(parts) == 2: return parts[0], parts[1], ''\n"
            "    elif len(parts) == 3: return parts[0], parts[1], parts[2]\n"
            "    return '', '', ''\n"

            "result = parse_name('John Doe')\n"
            "first, last, middle = result[0], result[1], result[2]\n"
            "```\n"

            "Use a named tuple.\n"
        ),
        test_code=(
            "r = parse_name('John Quincy Doe')\n"
            "assert r.first == 'John'\n"
            "assert r.middle == 'Quincy'\n"
            "assert r.last == 'Doe'\n"
            "r = parse_name('Alice Smith')\n"
            "assert r.first == 'Alice' and r.middle == '' and r.last == 'Smith'\n"
            "r = parse_name('')\n"
            "assert r.first == ''\n"
        ),
        solution=(
            "from collections import namedtuple\n"

            "ParsedName = namedtuple('ParsedName', ['first', 'middle', 'last'])\n"

            "def parse_name(full_name):\n"
            "    parts = full_name.strip().split()\n"
            "    if len(parts) == 2: return ParsedName(parts[0], '', parts[1])\n"
            "    elif len(parts) == 3: return ParsedName(parts[0], parts[1], parts[2])\n"
            "    return ParsedName('', '', '')\n"
        ),
        hints=['from collections import namedtuple', 'Return an instance of the named tuple.'],
    ))

    tasks.append(_task(
        "refactor_026", "refactoring", "medium",
        description=(
            "A recursive Fibonacci function recomputes values.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def fib(n):\n"
            "    if n <= 1: return n\n"
            "    return fib(n - 1) + fib(n - 2)\n"
            "```\n"

            "Add memoization to avoid exponential recomputation.\n"
        ),
        test_code=(
            "assert fib(0) == 0\n"
            "assert fib(1) == 1\n"
            "assert fib(10) == 55\n"
            "assert fib(30) == 832040\n"
        ),
        solution=(
            "from functools import lru_cache\n"

            "@lru_cache(maxsize=None)\n"
            "def fib(n):\n"
            "    if n <= 1: return n\n"
            "    return fib(n - 1) + fib(n - 2)\n"
        ),
        hints=['@lru_cache handles memoization automatically.'],
    ))

    tasks.append(_task(
        "refactor_027", "refactoring", "medium",
        description=(
            "Build a mapping from a list of tuples using a loop.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def build_index(pairs):\n"
            "    result = {}\n"
            "    for key, value in pairs:\n"
            "        result[key] = value\n"
            "    return result\n"
            "```\n"

            "Refactor with a dict comprehension.\n"
        ),
        test_code=(
            "assert build_index([('a', 1), ('b', 2)]) == {'a': 1, 'b': 2}\n"
            "assert build_index([]) == {}\n"
            "assert build_index([('x', 10)]) == {'x': 10}\n"
        ),
        solution=(
            "def build_index(pairs):\n"
            "    return {k: v for k, v in pairs}\n"
        ),
        hints=['{k: v for k, v in pairs} does the same thing.'],
    ))

    tasks.append(_task(
        "refactor_028", "refactoring", "medium",
        description=(
            "Three API endpoint functions duplicate input validation.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def create_user(data):\n"
            "    if not data.get('name'): raise ValueError('name required')\n"
            "    if not data.get('email'): raise ValueError('email required')\n"
            "    return {'id': 1, 'name': data['name']}\n"

            "def update_user(user_id, data):\n"
            "    if not data.get('name'): raise ValueError('name required')\n"
            "    if not data.get('email'): raise ValueError('email required')\n"
            "    return {'id': user_id, 'name': data['name']}\n"

            "def delete_user(user_id):\n"
            "    if not isinstance(user_id, int): raise ValueError('user_id must be int')\n"
            "    if user_id <= 0: raise ValueError('user_id must be positive')\n"
            "    return True\n"
            "```\n"

            "Extract a validate_required helper and a validate_id helper.\n"
        ),
        test_code=(
            "assert create_user({'name': 'A', 'email': 'a@b'}) == {'id': 1, 'name': 'A'}\n"
            "try:\n"
            "    create_user({'email': 'a@b'})\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
            "assert delete_user(1) is True\n"
            "try:\n"
            "    delete_user(-1)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
        solution=(
            "def _validate_required(data, *fields):\n"
            "    for f in fields:\n"
            "        if not data.get(f): raise ValueError(f'{f} required')\n"

            "def _validate_id(user_id):\n"
            "    if not isinstance(user_id, int) or user_id <= 0:\n"
            "        raise ValueError('user_id must be a positive integer')\n"

            "def create_user(data):\n"
            "    _validate_required(data, 'name', 'email')\n"
            "    return {'id': 1, 'name': data['name']}\n"

            "def update_user(user_id, data):\n"
            "    _validate_required(data, 'name', 'email')\n"
            "    return {'id': user_id, 'name': data['name']}\n"

            "def delete_user(user_id):\n"
            "    _validate_id(user_id)\n"
            "    return True\n"
        ),
        hints=['Use *args to accept variable number of required fields.', 'Each endpoint calls the shared validators.'],
    ))

    tasks.append(_task(
        "refactor_029", "refactoring", "medium",
        description=(
            "Group items by category with manual nested dict creation.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def group_by_category(items):\n"
            "    groups = {}\n"
            "    for item in items:\n"
            "        cat = item['category']\n"
            "        if cat not in groups:\n"
            "            groups[cat] = []\n"
            "        groups[cat].append(item['name'])\n"
            "    return groups\n"
            "```\n"

            "Refactor using defaultdict.\n"
        ),
        test_code=(
            "items = [\n"
            "    {'category': 'fruit', 'name': 'apple'},\n"
            "    {'category': 'veggie', 'name': 'carrot'},\n"
            "    {'category': 'fruit', 'name': 'banana'}]\n"
            "result = group_by_category(items)\n"
            "assert result == {'fruit': ['apple', 'banana'], 'veggie': ['carrot']}\n"
            "assert group_by_category([]) == {}\n"
        ),
        solution=(
            "from collections import defaultdict\n"

            "def group_by_category(items):\n"
            "    groups = defaultdict(list)\n"
            "    for item in items:\n"
            "        groups[item['category']].append(item['name'])\n"
            "    return dict(groups)\n"
        ),
        hints=['defaultdict(list) auto-creates empty lists.'],
    ))

    tasks.append(_task(
        "refactor_030", "refactoring", "medium",
        description=(
            "Two data exporters share structure but differ in delimiter.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def export_csv(data):\n"
            "    lines = [','.join(str(v) for v in row) for row in data]\n"
            "    header = ','.join(str(i) for i in range(len(data[0])))\n"
            "    return header + '\n' + '\n'.join(lines)\n"

            "def export_tsv(data):\n"
            "    lines = ['\t'.join(str(v) for v in row) for row in data]\n"
            "    header = '\t'.join(str(i) for i in range(len(data[0])))\n"
            "    return header + '\n' + '\n'.join(lines)\n"
            "```\n"

            "Refactor using a base class with a template method.\n"
        ),
        test_code=(
            "data = [[1, 2], [3, 4]]\n"
            "assert export_csv(data) == '0,1\\n1,2\\n3,4'\n"
            "assert export_tsv(data) == '0\\t1\\n1\\t2\\n3\\t4'\n"
        ),
        solution=(
            "class DataExporter:\n"
            "    delimiter = ','\n"
            "\n"
            "    def export(self, data):\n"
            "        header = self.delimiter.join(str(i) for i in range(len(data[0])))\n"
            "        lines = [self.delimiter.join(str(v) for v in row) for row in data]\n"
            "        return header + '\\n' + '\\n'.join(lines)\n"

            "def export_csv(data):\n"
            "    exp = DataExporter(); exp.delimiter = ','\n"
            "    return exp.export(data)\n"

            "def export_tsv(data):\n"
            "    exp = DataExporter(); exp.delimiter = '\t'\n"
            "    return exp.export(data)\n"
        ),
        hints=['Define a base class with a template method export().', 'Subclasses or instances override the delimiter.'],
    ))

    tasks.append(_task(
        "refactor_031", "refactoring", "medium",
        description=(
            "Manually wrap text at a given width.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def wrap_text(text, width=72):\n"
            "    words = text.split()\n"
            "    lines, current = [], ''\n"
            "    for word in words:\n"
            "        if len(current) + len(word) + 1 <= width:\n"
            "            current += (' ' if current else '') + word\n"
            "        else:\n"
            "            lines.append(current); current = word\n"
            "    if current: lines.append(current)\n"
            "    return '\n'.join(lines)\n"
            "```\n"

            "Refactor using textwrap.fill().\n"
        ),
        test_code=(
            "import textwrap\n"
            "text = 'The quick brown fox jumps over the lazy dog'\n"
            "expected = textwrap.fill(text, width=20)\n"
            "assert wrap_text(text, 20) == expected\n"
            "assert wrap_text('short') == 'short'\n"
            "assert wrap_text('') == ''\n"
        ),
        solution=(
            "import textwrap\n"

            "def wrap_text(text, width=72):\n"
            "    return textwrap.fill(text, width=width)\n"
        ),
        hints=['textwrap.fill() does exactly this.'],
    ))

    tasks.append(_task(
        "refactor_032", "refactoring", "medium",
        description=(
            "A class manually calls multiple handler functions.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class OrderSystem:\n"
            "    def __init__(self): self.handlers = []\n"
            "    def register(self, handler): self.handlers.append(handler)\n"
            "    def place_order(self, order):\n"
            "        for h in self.handlers: h(order)\n"
            "```\n"

            "Formalize the observer pattern.\n"
        ),
        test_code=(
            "sys2 = OrderSystem()\n"
            "results = []\n"
            "sys2.subscribe(lambda o: results.append(f'email:{o}'))\n"
            "sys2.subscribe(lambda o: results.append(f'sms:{o}'))\n"
            "sys2.place_order('widget')\n"
            "assert results == ['email:widget', 'sms:widget']\n"
        ),
        solution=(
            "class OrderSystem:\n"
            "    def __init__(self): self._observers = []\n"
            "    def subscribe(self, observer): self._observers.append(observer)\n"
            "    def unsubscribe(self, observer): self._observers.remove(observer)\n"
            "    def notify(self, event):\n"
            "        for obs in self._observers: obs(event)\n"
            "    def place_order(self, order): self.notify(order)\n"
        ),
        hints=['Rename register to subscribe.', 'Add unsubscribe for completeness.'],
    ))

    tasks.append(_task(
        "refactor_033", "refactoring", "medium",
        description=(
            "A vending machine uses a state variable with if/elif.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class VendingMachine:\n"
            "    def __init__(self): self.state = 'idle'; self.credit = 0\n"
            "    def insert_coin(self, amount):\n"
            "        if self.state == 'idle':\n"
            "            self.credit = amount; self.state = 'has_credit'\n"
            "            return f'Credit: {self.credit}'\n"
            "        return 'Not accepting coins'\n"
            "    def select_item(self, item):\n"
            "        if self.state == 'has_credit':\n"
            "            self.state = 'idle'; self.credit = 0\n"
            "            return f'Vended {item}'\n"
            "        return 'No credit'\n"
            "```\n"

            "Refactor using a state transition dict.\n"
        ),
        test_code=(
            "vm = VendingMachine()\n"
            "assert vm.insert_coin(50) == 'Credit: 50'\n"
            "assert vm.select_item('soda') == 'Vended soda'\n"
            "assert vm.select_item('soda') == 'No credit'\n"
            "assert vm.insert_coin(25) == 'Credit: 25'\n"
            "assert vm.insert_coin(10) == 'Not accepting coins'\n"
        ),
        solution=(
            "class VendingMachine:\n"
            "    def __init__(self):\n"
            "        self.state = 'idle'; self.credit = 0\n"
            "        self._transitions = {\n"
            "            ('idle', 'insert_coin'): self._handle_insert,\n"
            "            ('has_credit', 'select_item'): self._handle_vend,\n"
            "        }\n"
            "    def _handle_insert(self, amount):\n"
            "        self.credit = amount; self.state = 'has_credit'\n"
            "        return f'Credit: {self.credit}'\n"
            "    def _handle_vend(self, item):\n"
            "        self.state = 'idle'; self.credit = 0\n"
            "        return f'Vended {item}'\n"
            "    def insert_coin(self, amount):\n"
            "        handler = self._transitions.get((self.state, 'insert_coin'))\n"
            "        if handler: return handler(amount)\n"
            "        return 'Not accepting coins'\n"
            "    def select_item(self, item):\n"
            "        handler = self._transitions.get((self.state, 'select_item'))\n"
            "        if handler: return handler(item)\n"
            "        return 'No credit'\n"
        ),
        hints=['Map (state, action) to handler function.', 'Use a fallback for invalid transitions.'],
    ))

    tasks.append(_task(
        "refactor_034", "refactoring", "medium",
        description=(
            "A middleware pipeline checks conditions sequentially.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def handle_request(request):\n"
            "    if not request.get('auth'):\n"
            "        return {'status': 401, 'body': 'Unauthorized'}\n"
            "    if request.get('method') not in ('GET', 'POST'):\n"
            "        return {'status': 405, 'body': 'Method Not Allowed'}\n"
            "    if request.get('path', '').startswith('/admin'):\n"
            "        if not request.get('is_admin'):\n"
            "            return {'status': 403, 'body': 'Forbidden'}\n"
            "    return {'status': 200, 'body': 'OK'}\n"
            "```\n"

            "Refactor using a list of middleware functions.\n"
        ),
        test_code=(
            "assert handle_request({})['status'] == 401\n"
            "assert handle_request({'auth': True, 'method': 'DELETE', 'path': '/x'})['status'] == 405\n"
            "assert handle_request({'auth': True, 'method': 'GET', 'path': '/admin'})['status'] == 403\n"
            "assert handle_request({'auth': True, 'method': 'GET', 'path': '/admin', 'is_admin': True})['status'] == 200\n"
            "assert handle_request({'auth': True, 'method': 'GET', 'path': '/home'})['status'] == 200\n"
        ),
        solution=(
            "def _auth_check(r):\n"
            "    if not r.get('auth'): return {'status': 401, 'body': 'Unauthorized'}\n"

            "def _method_check(r):\n"
            "    if r.get('method') not in ('GET', 'POST'): return {'status': 405, 'body': 'Method Not Allowed'}\n"

            "def _admin_check(r):\n"
            "    if r.get('path', '').startswith('/admin') and not r.get('is_admin'):\n"
            "        return {'status': 403, 'body': 'Forbidden'}\n"

            "def handle_request(request):\n"
            "    for mw in [_auth_check, _method_check, _admin_check]:\n"
            "        result = mw(request)\n"
            "        if result is not None: return result\n"
            "    return {'status': 200, 'body': 'OK'}\n"
        ),
        hints=['Each middleware returns None if it passes.', 'The main function iterates through the chain.'],
    ))

    tasks.append(_task(
        "refactor_035", "refactoring", "medium",
        description=(
            "Check for key existence before accessing.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def safe_divide(data, num_key, den_key):\n"
            "    if num_key in data and den_key in data:\n"
            "        num, den = data[num_key], data[den_key]\n"
            "        if den != 0: return num / den\n"
            "    return None\n"
            "```\n"

            "Refactor using try/except (EAFP style).\n"
        ),
        test_code=(
            "assert safe_divide({'a': 10, 'b': 2}, 'a', 'b') == 5.0\n"
            "assert safe_divide({'a': 10}, 'a', 'b') is None\n"
            "assert safe_divide({'a': 10, 'b': 0}, 'a', 'b') is None\n"
            "assert safe_divide({}, 'a', 'b') is None\n"
        ),
        solution=(
            "def safe_divide(data, num_key, den_key):\n"
            "    try:\n"
            "        return data[num_key] / data[den_key]\n"
            "    except (KeyError, ZeroDivisionError):\n"
            "        return None\n"
        ),
        hints=['Wrap the access in a try block.', 'Catch KeyError and ZeroDivisionError.'],
    ))

    tasks.append(_task(
        "refactor_036", "refactoring", "medium",
        description=(
            "Construct a complex query with many optional parameters.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def build_query(table, select=None, where=None, order_by=None, limit=None, offset=None):\n"
            "    q = f'SELECT {select or \"*\"} FROM {table}'\n"
            "    if where: q += f' WHERE {where}'\n"
            "    if order_by: q += f' ORDER BY {order_by}'\n"
            "    if limit is not None: q += f' LIMIT {limit}'\n"
            "    if offset is not None: q += f' OFFSET {offset}'\n"
            "    return q\n"
            "```\n"

            "Refactor using a QueryBuilder class.\n"
        ),
        test_code=(
            "qb = QueryBuilder('users')\n"
            "assert qb.build() == 'SELECT * FROM users'\n"
            "qb2 = QueryBuilder('orders').select('id, total').where('total > 100').order_by('total DESC').limit(10)\n"
            "assert qb2.build() == 'SELECT id, total FROM orders WHERE total > 100 ORDER BY total DESC LIMIT 10'\n"
        ),
        solution=(
            "class QueryBuilder:\n"
            "    def __init__(self, table):\n"
            "        self._table = table; self._select = None\n"
            "        self._where = None; self._order_by = None\n"
            "        self._limit = None; self._offset = None\n"
            "    def select(self, cols): self._select = cols; return self\n"
            "    def where(self, cond): self._where = cond; return self\n"
            "    def order_by(self, c): self._order_by = c; return self\n"
            "    def limit(self, n): self._limit = n; return self\n"
            "    def offset(self, n): self._offset = n; return self\n"
            "    def build(self):\n"
            "        q = f'SELECT {self._select or \"*\"} FROM {self._table}'\n"
            "        if self._where: q += f' WHERE {self._where}'\n"
            "        if self._order_by: q += f' ORDER BY {self._order_by}'\n"
            "        if self._limit is not None: q += f' LIMIT {self._limit}'\n"
            "        if self._offset is not None: q += f' OFFSET {self._offset}'\n"
            "        return q\n"
        ),
        hints=['Each setter returns self for fluent chaining.', 'build() assembles the final string.'],
    ))

    tasks.append(_task(
        "refactor_037", "refactoring", "medium",
        description=(
            "Find the top N most common characters.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def top_chars(text, n):\n"
            "    freq = {}\n"
            "    for ch in text:\n"
            "        freq[ch] = freq.get(ch, 0) + 1\n"
            "    sorted_items = sorted(freq.items(), key=lambda x: -x[1])\n"
            "    return sorted_items[:n]\n"
            "```\n"

            "Refactor using collections.Counter.\n"
        ),
        test_code=(
            "assert top_chars('aabbbcc', 2) == [('b', 3), ('a', 2)]\n"
            "assert top_chars('abc', 5) == [('a', 1), ('b', 1), ('c', 1)]\n"
            "assert top_chars('', 3) == []\n"
        ),
        solution=(
            "from collections import Counter\n"
            "\n"
            "def top_chars(text, n):\n"
            "    return sorted(Counter(text).items(), key=lambda x: (-x[1], x[0]))[:n]\n"
        ),
        hints=['Counter.most_common(n) does exactly this.'],
    ))

    tasks.append(_task(
        "refactor_038", "refactoring", "medium",
        description=(
            "Multiple functions set and restore a global config value.\n"

            "ORIGINAL:\n"
            "```python\n"
            "import config\n"
            "def task_a():\n"
            "    old = config.DEBUG; config.DEBUG = True\n"
            "    try: return _run_a()\n"
            "    finally: config.DEBUG = old\n"
            "def task_b():\n"
            "    old = config.DEBUG; config.DEBUG = False\n"
            "    try: return _run_b()\n"
            "    finally: config.DEBUG = old\n"
            "```\n"

            "Create a context manager that temporarily overrides a config value.\n"
        ),
        test_code=(
            "import types\n"
            "config = types.SimpleNamespace(DEBUG=False)\n"
            "def _run_a(): return 'a done'\n"
            "def _run_b(): return 'b done'\n"
            "def task_a():\n"
            "    with override_config('DEBUG', True):\n"
            "        assert config.DEBUG is True\n"
            "        return _run_a()\n"
            "def task_b():\n"
            "    with override_config('DEBUG', False):\n"
            "        assert config.DEBUG is False\n"
            "        return _run_b()\n"
            "assert task_a() == 'a done'\n"
            "assert config.DEBUG is False\n"
            "assert task_b() == 'b done'\n"
        ),
        solution=(
            "from contextlib import contextmanager\n"

            "@contextmanager\n"
            "def override_config(key, value):\n"
            "    old = getattr(config, key)\n"
            "    setattr(config, key, value)\n"
            "    try: yield\n"
            "    finally: setattr(config, key, old)\n"

            "def task_a():\n"
            "    with override_config('DEBUG', True): return _run_a()\n"

            "def task_b():\n"
            "    with override_config('DEBUG', False): return _run_b()\n"
        ),
        hints=['Use contextlib.contextmanager.', 'getattr/setattr make it generic.'],
    ))

    tasks.append(_task(
        "refactor_039", "refactoring", "medium",
        description=(
            "Find common elements between two lists with nested loops.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def common_elements(a, b):\n"
            "    result = []\n"
            "    for item in a:\n"
            "        for other in b:\n"
            "            if item == other and item not in result:\n"
            "                result.append(item)\n"
            "    return result\n"
            "```\n"

            "Refactor using set intersection.\n"
        ),
        test_code=(
            "assert common_elements([1, 2, 3, 4], [3, 4, 5, 6]) == [3, 4]\n"
            "assert common_elements([1, 2], [3, 4]) == []\n"
            "assert common_elements([], [1, 2]) == []\n"
        ),
        solution=(
            "def common_elements(a, b):\n"
            "    return list(set(a) & set(b))\n"
        ),
        hints=['set(a) & set(b) gives the intersection.'],
    ))

    tasks.append(_task(
        "refactor_040", "refactoring", "medium",
        description=(
            "Read a file line by line with manual EOF check.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def count_lines(filepath):\n"
            "    count = 0\n"
            "    with open(filepath) as f:\n"
            "        while True:\n"
            "            line = f.readline()\n"
            "            if line == '': break\n"
            "            count += 1\n"
            "    return count\n"
            "```\n"

            "Refactor to iterate directly over the file object.\n"
        ),
        test_code=(
            "import tempfile, os\n"
            "with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:\n"
            "    f.write('line1\\nline2\\nline3\\n')\n"
            "    tmppath = f.name\n"
            "assert count_lines(tmppath) == 3\n"
            "os.unlink(tmppath)\n"
        ),
        solution=(
            "def count_lines(filepath):\n"
            "    with open(filepath) as f:\n"
            "        return sum(1 for _ in f)\n"
        ),
        hints=['File objects are iterable directly.', 'Use sum with a generator.'],
    ))

    tasks.append(_task(
        "refactor_041", "refactoring", "medium",
        description=(
            "Flatten a nested list of lists.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def flatten(lists):\n"
            "    result = []\n"
            "    for sublist in lists:\n"
            "        for item in sublist:\n"
            "            result.append(item)\n"
            "    return result\n"
            "```\n"

            "Refactor using itertools.chain.from_iterable.\n"
        ),
        test_code=(
            "assert flatten([[1, 2], [3, 4], [5]]) == [1, 2, 3, 4, 5]\n"
            "assert flatten([]) == []\n"
            "assert flatten([[], [1], []]) == [1]\n"
        ),
        solution=(
            "from itertools import chain\n"

            "def flatten(lists):\n"
            "    return list(chain.from_iterable(lists))\n"
        ),
        hints=['itertools.chain.from_iterable flattens one level.'],
    ))

    tasks.append(_task(
        "refactor_042", "refactoring", "medium",
        description=(
            "Hard-coded magic numbers scattered through the code.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def calculate_shipping(weight, distance, is_express):\n"
            "    base = 5.0; per_kg = weight * 0.5; per_km = distance * 0.01\n"
            "    if is_express: return round((base + per_kg + per_km) * 2.5, 2)\n"
            "    if weight > 20: return round((base + per_kg + per_km) * 1.5, 2)\n"
            "    return round(base + per_kg + per_km, 2)\n"
            "```\n"

            "Extract all magic numbers into named constants.\n"
        ),
        test_code=(
            "assert calculate_shipping(5, 100, False) == 12.5\n"
            "assert calculate_shipping(5, 100, True) == 31.25\n"
            "assert calculate_shipping(25, 100, False) == 21.75\n"
        ),
        solution=(
            "BASE_FEE = 5.0\n"
            "PER_KG_RATE = 0.1\n"
            "PER_KM_RATE = 0.07\n"
            "EXPRESS_MULTIPLIER = 2.5\n"
            "HEAVY_MULTIPLIER = 1.5\n"
            "HEAVY_THRESHOLD_KG = 20\n"

            "def calculate_shipping(weight, distance, is_express):\n"
            "    subtotal = BASE_FEE + weight * PER_KG_RATE + distance * PER_KM_RATE\n"
            "    if is_express: return round(subtotal * EXPRESS_MULTIPLIER, 2)\n"
            "    if weight > HEAVY_THRESHOLD_KG: return round(subtotal * HEAVY_MULTIPLIER, 2)\n"
            "    return round(subtotal, 2)\n"
        ),
        hints=['Give each magic number a descriptive UPPER_CASE name.', 'Place constants at module level.'],
    ))

    tasks.append(_task(
        "refactor_043", "refactoring", "medium",
        description=(
            "Pass around many configuration parameters as individual arguments.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def connect(host, port, user, password, db, timeout=30, ssl=True):\n"
            "    return f'Connected to {user}@{host}:{port}/{db} timeout={timeout} ssl={ssl}'\n"

            "def query(conn_str, sql, fetch_size=1000, readonly=False):\n"
            "    return f'{conn_str} | {sql} | size={fetch_size} | ro={readonly}'\n"
            "```\n"

            "Group config into a dataclass.\n"
        ),
        test_code=(
            "cfg = DBConfig(host='localhost', port=5432, user='admin', password='s3cret', db='mydb')\n"
            "result = connect(cfg)\n"
            "assert 'localhost' in result and 'admin' in result\n"
            "qcfg = QueryConfig(fetch_size=500, readonly=True)\n"
            "result2 = query(result, 'SELECT 1', qcfg)\n"
            "assert 'size=500' in result2 and 'ro=True' in result2\n"
        ),
        solution=(
            "from dataclasses import dataclass\n"

            "@dataclass\n"
            "class DBConfig:\n"
            "    host: str; port: int; user: str; password: str; db: str\n"
            "    timeout: int = 30; ssl: bool = True\n"

            "@dataclass\n"
            "class QueryConfig:\n"
            "    fetch_size: int = 1000; readonly: bool = False\n"

            "def connect(cfg: DBConfig):\n"
            "    return f'Connected to {cfg.user}@{cfg.host}:{cfg.port}/{cfg.db} timeout={cfg.timeout} ssl={cfg.ssl}'\n"

            "def query(conn_str, sql, cfg: QueryConfig = None):\n"
            "    if cfg is None: cfg = QueryConfig()\n"
            "    return f'{conn_str} | {sql} | size={cfg.fetch_size} | ro={cfg.readonly}'\n"
        ),
        hints=['Use @dataclass with default values for optional fields.', 'Replace positional args with the config object.'],
    ))

    tasks.append(_task(
        "refactor_044", "refactoring", "medium",
        description=(
            "A class has methods that compute values from stored data.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class ShoppingCart:\n"
            "    def __init__(self): self.items = []\n"
            "    def add(self, name, price, qty):\n"
            "        self.items.append({'name': name, 'price': price, 'qty': qty})\n"
            "    def get_total(self):\n"
            "        return sum(item['price'] * item['qty'] for item in self.items)\n"
            "    def get_item_count(self):\n"
            "        return sum(item['qty'] for item in self.items)\n"
            "```\n"

            "Convert get_total and get_item_count to @property.\n"
        ),
        test_code=(
            "cart = ShoppingCart()\n"
            "cart.add('apple', 1.0, 3)\n"
            "cart.add('banana', 0.5, 6)\n"
            "assert cart.total == 6.0\n"
            "assert cart.item_count == 9\n"
            "cart.add('cherry', 2.0, 1)\n"
            "assert cart.total == 8.0\n"
            "assert cart.item_count == 10\n"
        ),
        solution=(
            "class ShoppingCart:\n"
            "    def __init__(self): self.items = []\n"
            "    def add(self, name, price, qty):\n"
            "        self.items.append({'name': name, 'price': price, 'qty': qty})\n"
            "    @property\n"
            "    def total(self):\n"
            "        return sum(item['price'] * item['qty'] for item in self.items)\n"
            "    @property\n"
            "    def item_count(self):\n"
            "        return sum(item['qty'] for item in self.items)\n"
        ),
        hints=['Add @property decorator.', 'Rename to a noun (total, not get_total).'],
    ))

    tasks.append(_task(
        "refactor_045", "refactoring", "medium",
        description=(
            "Nested callbacks for sequential async operations.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def fetch_user_profile(user_id, callback):\n"
            "    def on_user(user):\n"
            "        def on_posts(posts):\n"
            "            def on_comments(comments):\n"
            "                callback({'user': user, 'posts': posts, 'comments': comments})\n"
            "            get_comments(posts, on_comments)\n"
            "        get_posts(user['id'], on_posts)\n"
            "    get_user(user_id, on_user)\n"
            "```\n"

            "Refactor into sequential async functions.\n"
        ),
        test_code=(
            "import asyncio\n"
            "async def get_user(uid): return {'id': uid, 'name': 'A'}\n"
            "async def get_posts(uid): return ['p1', 'p2']\n"
            "async def get_comments(posts): return ['c1']\n"
            "result = asyncio.run(fetch_user_profile(1))\n"
            "assert result == {'user': {'id': 1, 'name': 'A'}, 'posts': ['p1', 'p2'], 'comments': ['c1']}\n"
        ),
        solution=(
            "async def fetch_user_profile(user_id):\n"
            "    user = await get_user(user_id)\n"
            "    posts = await get_posts(user['id'])\n"
            "    comments = await get_comments(posts)\n"
            "    return {'user': user, 'posts': posts, 'comments': comments}\n"
        ),
        hints=['Use async def and await instead of callbacks.', 'Each call becomes a sequential line.'],
    ))

    tasks.append(_task(
        "refactor_046", "refactoring", "medium",
        description=(
            "Access deeply nested dict values with repeated bracket notation.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def get_nested(data, *keys):\n"
            "    current = data\n"
            "    for key in keys:\n"
            "        if isinstance(current, dict) and key in current:\n"
            "            current = current[key]\n"
            "        else: return None\n"
            "    return current\n"
            "```\n"

            "Refactor using functools.reduce.\n"
        ),
        test_code=(
            "d = {'a': {'b': {'c': 42}}}\n"
            "assert get_nested(d, 'a', 'b', 'c') == 42\n"
            "assert get_nested(d, 'a', 'x') is None\n"
            "assert get_nested(d, 'x') is None\n"
            "assert get_nested({}, 'a') is None\n"
        ),
        solution=(
            "from functools import reduce\n"

            "def get_nested(data, *keys):\n"
            "    try: return reduce(lambda d, k: d[k], keys, data)\n"
            "    except (KeyError, TypeError): return None\n"
        ),
        hints=['reduce chains the lookups. Wrap in try/except.'],
    ))

    tasks.append(_task(
        "refactor_047", "refactoring", "medium",
        description=(
            "A class with many instances wastes memory with __dict__.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class Particle:\n"
            "    def __init__(self, x, y, z, vx, vy, vz, mass):\n"
            "        self.x = x; self.y = y; self.z = z\n"
            "        self.vx = vx; self.vy = vy; self.vz = vz; self.mass = mass\n"
            "    def kinetic_energy(self):\n"
            "        return 0.5 * self.mass * (self.vx**2 + self.vy**2 + self.vz**2)\n"
            "```\n"

            "Add __slots__ to reduce memory.\n"
        ),
        test_code=(
            "p = Particle(0, 0, 0, 1, 2, 3, 1.0)\n"
            "assert p.kinetic_energy() == 7.0\n"
            "assert hasattr(p, '__slots__')\n"
            "assert not hasattr(p, '__dict__')\n"
        ),
        solution=(
            "class Particle:\n"
            "    __slots__ = ('x', 'y', 'z', 'vx', 'vy', 'vz', 'mass')\n"

            "    def __init__(self, x, y, z, vx, vy, vz, mass):\n"
            "        self.x = x; self.y = y; self.z = z\n"
            "        self.vx = vx; self.vy = vy; self.vz = vz; self.mass = mass\n"

            "    def kinetic_energy(self):\n"
            "        return 0.5 * self.mass * (self.vx**2 + self.vy**2 + self.vz**2)\n"
        ),
        hints=['__slots__ replaces __dict__ with a fixed attribute set.'],
    ))

    tasks.append(_task(
        "refactor_048", "refactoring", "medium",
        description=(
            "Apply a transformation and filter in two passes.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def process_scores(scores):\n"
            "    doubled = [s * 2 for s in scores]\n"
            "    return [d for d in doubled if d >= 60]\n"
            "```\n"

            "Combine into a single comprehension.\n"
        ),
        test_code=(
            "assert process_scores([20, 30, 40, 50]) == [60, 80, 100]\n"
            "assert process_scores([10, 10, 10]) == []\n"
            "assert process_scores([50, 60]) == [100, 120]\n"
        ),
        solution=(
            "def process_scores(scores):\n"
            "    return [s * 2 for s in scores if s * 2 >= 60]\n"
        ),
        hints=['A single comprehension can replace both loops.'],
    ))

    tasks.append(_task(
        "refactor_049", "refactoring", "medium",
        description=(
            "Old-style % and .format() string formatting.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def format_user(user):\n"
            "    return 'User: %s (age: %d)' % (user['name'], user['age'])\n"

            "def format_address(addr):\n"
            "    return '{street}, {city}, {state} {zip}'.format(\n"
            "        street=addr['street'], city=addr['city'],\n"
            "        state=addr['state'], zip=addr['zip'])\n"
            "```\n"

            "Modernize to use f-strings.\n"
        ),
        test_code=(
            "assert format_user({'name': 'Alice', 'age': 30}) == 'User: Alice (age: 30)'\n"
            "assert format_address({'street': '123 Main', 'city': 'Springfield', 'state': 'IL', 'zip': '62704'}) == '123 Main, Springfield, IL 62704'\n"
        ),
        solution=(
            "def format_user(user):\n"
            "    return f\"User: {user['name']} (age: {user['age']})\"\n"
            "\n"
            "def format_address(addr):\n"
            "    return f\"{addr['street']}, {addr['city']}, {addr['state']} {addr['zip']}\"\n"
        ),
        hints=['Replace %s/%d and .format() with f-strings.'],
    ))

    tasks.append(_task(
        "refactor_050", "refactoring", "medium",
        description=(
            "Identical try/except blocks in multiple functions.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def read_json(path):\n"
            "    try:\n"
            "        with open(path) as f: return json.load(f)\n"
            "    except (IOError, ValueError) as e: return {'error': str(e)}\n"

            "def read_yaml(path):\n"
            "    try:\n"
            "        with open(path) as f: return yaml.safe_load(f)\n"
            "    except (IOError, ValueError) as e: return {'error': str(e)}\n"
            "```\n"

            "Extract a helper for the error handling.\n"
        ),
        test_code=(
            "import tempfile, os, json\n"
            "with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:\n"
            "    json.dump({'ok': True}, f); tmppath = f.name\n"
            "assert read_json(tmppath) == {'ok': True}\n"
            "assert 'error' in read_json('/nonexistent/path')\n"
            "os.unlink(tmppath)\n"
        ),
        solution=(
            "def safe_read(reader_fn, path):\n"
            "    try: return reader_fn(path)\n"
            "    except (IOError, ValueError) as e: return {'error': str(e)}\n"

            "def read_json(path):\n"
            "    import json\n"
            "    return safe_read(lambda p: json.load(open(p)), path)\n"

            "def read_yaml(path):\n"
            "    import yaml\n"
            "    return safe_read(lambda p: yaml.safe_load(open(p)), path)\n"
        ),
        hints=['Create a safe_read helper.', 'Each reader just does its specific parsing.'],
    ))

    # ── HARD: 15 tasks ────────────────────────────────────────────

    tasks.append(_task(
        "refactor_051", "refactoring", "hard",
        description=(
            "A function processes ETL data end-to-end.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def etl_process(raw_data):\n"
            "    cleaned = []\n"
            "    for row in raw_data:\n"
            "        if row.get('valid') and row.get('amount', 0) > 0:\n"
            "            cleaned.append({'id': row['id'].strip(), 'name': row['name'].strip().title(),\n"
            "                           'amount': round(float(row['amount']), 2)})\n"
            "    seen = set(); deduped = []\n"
            "    for row in cleaned:\n"
            "        if row['id'] not in seen: seen.add(row['id']); deduped.append(row)\n"
            "    from collections import defaultdict\n"
            "    groups = defaultdict(float)\n"
            "    for row in deduped: groups[row['name']] += row['amount']\n"
            "    return [f'{name}: ${total:.2f}' for name, total in sorted(groups.items())]\n"
            "```\n"

            "Break into four named pipeline stages.\n"
        ),
        test_code=(
            "data = [\n"
            "    {'id': ' 1 ', 'name': 'alice', 'amount': '10.5', 'valid': True},\n"
            "    {'id': '2', 'name': 'bob', 'amount': '20', 'valid': True},\n"
            "    {'id': ' 1 ', 'name': 'alice', 'amount': '5.5', 'valid': True},\n"
            "    {'id': '3', 'name': 'charlie', 'amount': '-5', 'valid': True},\n"
            "    {'id': '4', 'name': 'dave', 'amount': '10', 'valid': False}]\n"
            "assert etl_process(data) == ['Alice: $10.50', 'Bob: $20.00']\n"
        ),
        solution=(
            "from collections import defaultdict\n"

            "def _clean(raw):\n"
            "    result = []\n"
            "    for r in raw:\n"
            "        if not r.get('valid'):\n"
            "            continue\n"
            "        try:\n"
            "            amt = float(r.get('amount', 0))\n"
            "        except (ValueError, TypeError):\n"
            "            continue\n"
            "        if amt > 0:\n"
            "            result.append({'id': r['id'].strip(), 'name': r['name'].strip().title(),\n"
            "                          'amount': round(amt, 2)})\n"
            "    return result\n"

            "def _deduplicate(rows):\n"
            "    seen = set(); result = []\n"
            "    for row in rows:\n"
            "        if row['id'] not in seen: seen.add(row['id']); result.append(row)\n"
            "    return result\n"

            "def _aggregate(rows):\n"
            "    groups = defaultdict(float)\n"
            "    for row in rows: groups[row['name']] += row['amount']\n"
            "    return groups\n"

            "def _format(groups):\n"
            "    return [f'{name}: ${total:.2f}' for name, total in sorted(groups.items())]\n"

            "def etl_process(raw_data):\n"
            "    return _format(_aggregate(_deduplicate(_clean(raw_data))))\n"
        ),
        hints=['Each stage is a pure function.', 'The main function chains the stages.'],
    ))

    tasks.append(_task(
        "refactor_052", "refactoring", "hard",
        description=(
            "A sort function uses if/elif to pick algorithm.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def smart_sort(data, algorithm='auto'):\n"
            "    if algorithm == 'auto': return sorted(data)\n"
            "    elif algorithm == 'bubble':\n"
            "        arr = list(data)\n"
            "        for i in range(len(arr)):\n"
            "            for j in range(0, len(arr)-i-1):\n"
            "                if arr[j] > arr[j+1]: arr[j], arr[j+1] = arr[j+1], arr[j]\n"
            "        return arr\n"
            "    elif algorithm == 'quick':\n"
            "        if len(data) <= 1: return list(data)\n"
            "        pivot = data[0]\n"
            "        return smart_sort([x for x in data[1:] if x <= pivot]) + [pivot] + smart_sort([x for x in data[1:] if x > pivot])\n"
            "    return sorted(data)\n"
            "```\n"

            "Refactor with strategy objects.\n"
        ),
        test_code=(
            "assert smart_sort([3, 1, 2]) == [1, 2, 3]\n"
            "assert smart_sort([3, 1, 2], 'bubble') == [1, 2, 3]\n"
            "assert smart_sort([3, 1, 2], 'quick') == [1, 2, 3]\n"
            "assert smart_sort([]) == []\n"
        ),
        solution=(
            "def _bubble_sort(data):\n"
            "    arr = list(data)\n"
            "    for i in range(len(arr)):\n"
            "        for j in range(0, len(arr)-i-1):\n"
            "            if arr[j] > arr[j+1]: arr[j], arr[j+1] = arr[j+1], arr[j]\n"
            "    return arr\n"

            "def _quick_sort(data):\n"
            "    if len(data) <= 1: return list(data)\n"
            "    pivot = data[0]\n"
            "    return _quick_sort([x for x in data[1:] if x <= pivot]) + [pivot] + _quick_sort([x for x in data[1:] if x > pivot])\n"

            "_ALGORITHMS = {'bubble': _bubble_sort, 'quick': _quick_sort, 'auto': sorted}\n"

            "def smart_sort(data, algorithm='auto'):\n"
            "    return _ALGORITHMS.get(algorithm, sorted)(data)\n"
        ),
        hints=['Each algorithm becomes a standalone function.', 'A dict maps algorithm name to function.'],
    ))

    tasks.append(_task(
        "refactor_053", "refactoring", "hard",
        description=(
            "A TCP connection class has a state field checked everywhere.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class TCPConnection:\n"
            "    def __init__(self): self.state = 'closed'; self.buffer = ''\n"
            "    def open(self):\n"
            "        if self.state == 'closed': self.state = 'open'; return 'Connection opened'\n"
            "        raise RuntimeError(f'Cannot open from {self.state}')\n"
            "    def send(self, data):\n"
            "        if self.state == 'open': self.buffer += data; return f'Sent {len(data)} bytes'\n"
            "        raise RuntimeError(f'Cannot send from {self.state}')\n"
            "    def close(self):\n"
            "        if self.state == 'open': self.state = 'closed'; self.buffer = ''; return 'Connection closed'\n"
            "        raise RuntimeError(f'Cannot close from {self.state}')\n"
            "```\n"

            "Refactor using the State pattern.\n"
        ),
        test_code=(
            "conn = TCPConnection()\n"
            "assert conn.open() == 'Connection opened'\n"
            "assert conn.send('hello') == 'Sent 5 bytes'\n"
            "assert conn.close() == 'Connection closed'\n"
            "try:\n"
            "    conn.send('fail')\n"
            "    assert False\n"
            "except RuntimeError:\n"
            "    pass\n"
        ),
        solution=(
            "class ClosedState:\n"
            "    def open(self, conn): conn.state = OpenState(); return 'Connection opened'\n"
            "    def send(self, conn, data): raise RuntimeError('Cannot send from closed')\n"
            "    def close(self, conn): raise RuntimeError('Cannot close from closed')\n"

            "class OpenState:\n"
            "    def open(self, conn): raise RuntimeError('Cannot open from open')\n"
            "    def send(self, conn, data): conn.buffer += data; return f'Sent {len(data)} bytes'\n"
            "    def close(self, conn): conn.state = ClosedState(); conn.buffer = ''; return 'Connection closed'\n"

            "class TCPConnection:\n"
            "    def __init__(self): self.state = ClosedState(); self.buffer = ''\n"
            "    def open(self): return self.state.open(self)\n"
            "    def send(self, data): return self.state.send(self, data)\n"
            "    def close(self): return self.state.close(self)\n"
        ),
        hints=['Each state is a class with methods for every action.', 'Transitions replace the state object on the connection.'],
    ))

    tasks.append(_task(
        "refactor_054", "refactoring", "hard",
        description=(
            "A function manually handles auth, logging, and caching inline.\n"

            "ORIGINAL:\n"
            "```python\n"
            "import time\n"
            "_cache = {}\n"
            "def get_resource(user, resource_id):\n"
            "    if not user.get('authenticated'): return {'error': 'unauthorized'}\n"
            "    key = f'{user[\"id\"]}:{resource_id}'\n"
            "    if key in _cache: return _cache[key]\n"
            "    print(f'[{time.time()}] Fetching resource {resource_id}')\n"
            "    result = {'id': resource_id, 'data': 'secret'}\n"
            "    _cache[key] = result; return result\n"
            "```\n"

            "Extract three decorators.\n"
        ),
        test_code=(
            "calls = []\n"
            "def get_resource_decorated(user, resource_id):\n"
            "    calls.append('called')\n"
            "    return {'id': resource_id, 'data': 'secret'}\n"
            "decorated = log_call(require_auth(cache_result(get_resource_decorated)))\n"
            "result = decorated({'id': 1, 'authenticated': True}, 'r1')\n"
            "assert result == {'id': 'r1', 'data': 'secret'}\n"
            "result2 = decorated({'id': 1, 'authenticated': True}, 'r1')\n"
            "assert result2 == {'id': 'r1', 'data': 'secret'}\n"
            "assert len(calls) == 1\n"
            "try:\n"
            "    decorated({'authenticated': False}, 'r2')\n"
            "    assert False\n"
            "except PermissionError:\n"
            "    pass\n"
        ),
        solution=(
            "import functools\n"

            "def require_auth(fn):\n"
            "    @functools.wraps(fn)\n"
            "    def wrapper(user, *args, **kwargs):\n"
            "        if not user.get('authenticated'): raise PermissionError('unauthorized')\n"
            "        return fn(user, *args, **kwargs)\n"
            "    return wrapper\n"

            "_cache = {}\n"
            "def cache_result(fn):\n"
            "    @functools.wraps(fn)\n"
            "    def wrapper(user, resource_id):\n"
            "        key = f'{user[\"id\"]}:{resource_id}'\n"
            "        if key in _cache: return _cache[key]\n"
            "        result = fn(user, resource_id)\n"
            "        _cache[key] = result; return result\n"
            "    return wrapper\n"

            "def log_call(fn):\n"
            "    @functools.wraps(fn)\n"
            "    def wrapper(*args, **kwargs):\n"
            "        import time; print(f'[{time.time()}] Calling {fn.__name__}')\n"
            "        return fn(*args, **kwargs)\n"
            "    return wrapper\n"
        ),
        hints=['Each decorator handles one concern.', 'Stack them with @syntax.'],
    ))

    tasks.append(_task(
        "refactor_055", "refactoring", "hard",
        description=(
            "Recursively search a JSON-like structure for a key.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def find_value(data, target_key):\n"
            "    if isinstance(data, dict):\n"
            "        for key, value in data.items():\n"
            "            if key == target_key: return value\n"
            "            result = find_value(value, target_key)\n"
            "            if result is not None: return result\n"
            "    elif isinstance(data, list):\n"
            "        for item in data:\n"
            "            result = find_value(item, target_key)\n"
            "            if result is not None: return result\n"
            "    return None\n"
            "```\n"

            "Refactor using a visitor pattern.\n"
        ),
        test_code=(
            "data = {'a': {'b': {'target': 42}}, 'c': [1, 2, {'target': 99}]}\n"
            "assert find_value(data, 'target') == 42\n"
            "assert find_value(data, 'a') == {'b': {'target': 42}}\n"
            "assert find_value(data, 'missing') is None\n"
            "assert find_value([], 'x') is None\n"
        ),
        solution=(
            "def _visit_dict(data, target_key):\n"
            "    for key, value in data.items():\n"
            "        if key == target_key: return value\n"
            "        result = find_value(value, target_key)\n"
            "        if result is not None: return result\n"
            "    return None\n"

            "def _visit_list(data, target_key):\n"
            "    for item in data:\n"
            "        result = find_value(item, target_key)\n"
            "        if result is not None: return result\n"
            "    return None\n"

            "_VISITORS = {dict: _visit_dict, list: _visit_list}\n"

            "def find_value(data, target_key):\n"
            "    visitor = _VISITORS.get(type(data))\n"
            "    return visitor(data, target_key) if visitor else None\n"
        ),
        hints=['Map type to a visitor function.', 'Each visitor handles one container type.'],
    ))

    tasks.append(_task(
        "refactor_056", "refactoring", "hard",
        description=(
            "Evaluate simple math expressions from tokens.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def evaluate(tokens):\n"
            "    stack = []\n"
            "    for token in tokens:\n"
            "        if token in ('+', '-', '*', '/'):\n"
            "            b, a = stack.pop(), stack.pop()\n"
            "            if token == '+': stack.append(a + b)\n"
            "            elif token == '-': stack.append(a - b)\n"
            "            elif token == '*': stack.append(a * b)\n"
            "            elif token == '/': stack.append(a / b)\n"
            "        else: stack.append(float(token))\n"
            "    return stack[0]\n"
            "```\n"

            "Refactor using a dispatch dict.\n"
        ),
        test_code=(
            "assert evaluate([3, 4, '+']) == 7.0\n"
            "assert evaluate([5, 3, '-']) == 2.0\n"
            "assert evaluate([2, 6, '*']) == 12.0\n"
            "assert evaluate([10, 2, '/']) == 5.0\n"
            "assert evaluate([1, 2, '+', 3, '*']) == 9.0\n"
        ),
        solution=(
            "def evaluate(tokens):\n"
            "    ops = {\n"
            "        '+': lambda a, b: a + b, '-': lambda a, b: a - b,\n"
            "        '*': lambda a, b: a * b, '/': lambda a, b: a / b,\n"
            "    }\n"
            "    stack = []\n"
            "    for token in tokens:\n"
            "        if token in ops:\n"
            "            b, a = stack.pop(), stack.pop()\n"
            "            stack.append(ops[token](a, b))\n"
            "        else:\n"
            "            stack.append(float(token))\n"
            "    return stack[0]\n"
        ),
        hints=['Define a dispatch dict mapping operator to lambda.', 'Look up the operator and apply it.'],
    ))

    tasks.append(_task(
        "refactor_057", "refactoring", "hard",
        description=(
            "Validation logic is mixed into business functions.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def create_order(customer_id, items, total):\n"
            "    if not isinstance(customer_id, int) or customer_id <= 0:\n"
            "        raise ValueError('Invalid customer_id')\n"
            "    if not isinstance(items, list) or len(items) == 0:\n"
            "        raise ValueError('Items must be a non-empty list')\n"
            "    if not isinstance(total, (int, float)) or total < 0:\n"
            "        raise ValueError('Invalid total')\n"
            "    return {'customer_id': customer_id, 'items': items, 'total': total}\n"
            "```\n"

            "Create a decorator factory @validate.\n"
        ),
        test_code=(
            "@validate(customer_id=(int, True), items=(list, True), total=((int, float), True))\n"
            "def create_order(customer_id, items, total):\n"
            "    return {'customer_id': customer_id, 'items': items, 'total': total}\n"

            "assert create_order(1, ['a'], 10.0) == {'customer_id': 1, 'items': ['a'], 'total': 10.0}\n"
            "try:\n"
            "    create_order(-1, ['a'], 10)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
            "try:\n"
            "    create_order(1, [], 10)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
        solution=(
            "import functools, inspect\n"

            "def validate(**specs):\n"
            "    def decorator(fn):\n"
            "        @functools.wraps(fn)\n"
            "        def wrapper(*args, **kwargs):\n"
            "            bound = inspect.signature(fn).bind(*args, **kwargs)\n"
            "            for name, (type_spec, required) in specs.items():\n"
            "                value = bound.arguments.get(name)\n"
            "                if required and value is None:\n"
            "                    raise ValueError(f'{name} is required')\n"
            "                if value is not None and not isinstance(value, type_spec):\n"
            "                    raise ValueError(f'{name} must be {type_spec}')\n"
            "                if name == 'items' and isinstance(value, list) and len(value) == 0:\n"
            "                    raise ValueError('Items must be a non-empty list')\n"
            "                if name == 'customer_id' and isinstance(value, int) and value <= 0:\n"
            "                    raise ValueError('Invalid customer_id')\n"
            "                if name == 'total' and isinstance(value, (int, float)) and value < 0:\n"
            "                    raise ValueError('Invalid total')\n"
            "            return fn(*args, **kwargs)\n"
            "        return wrapper\n"
            "    return decorator\n"
        ),
        hints=['Use inspect.signature to bind args.', 'Each spec entry is (type_tuple, required_bool).'],
    ))

    tasks.append(_task(
        "refactor_058", "refactoring", "hard",
        description=(
            "Build HTML with string concatenation.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def build_page(title, headings, paragraphs, links):\n"
            "    html = '<html><head><title>' + title + '</title></head><body>'\n"
            "    for h in headings: html += '<h1>' + h + '</h1>'\n"
            "    for p in paragraphs: html += '<p>' + p + '</p>'\n"
            "    html += '<ul>'\n"
            "    for text, href in links:\n"
            "        html += '<li><a href=\"' + href + '\">' + text + '</a></li>'\n"
            "    html += '</ul></body></html>'\n"
            "    return html\n"
            "```\n"

            "Refactor using an HTMLBuilder class.\n"
        ),
        test_code=(
            "page = HTMLBuilder('My Page').h1('Welcome').p('Hello world').link('Click', 'http://example.com').build()\n"
            "assert '<title>My Page</title>' in page\n"
            "assert '<h1>Welcome</h1>' in page\n"
            "assert '<p>Hello world</p>' in page\n"
            "assert 'Click' in page\n"
            "assert page.startswith('<html>')\n"
            "assert page.endswith('</html>')\n"
        ),
        solution=(
            "class HTMLBuilder:\n"
            "    def __init__(self, title):\n"
            "        self._title = title; self._parts = []\n"
            "    def h1(self, text): self._parts.append(f'<h1>{text}</h1>'); return self\n"
            "    def p(self, text): self._parts.append(f'<p>{text}</p>'); return self\n"
            "    def link(self, text, href):\n"
            "        self._parts.append(f'<li><a href=\"{href}\">{text}</a></li>'); return self\n"
            "    def build(self):\n"
            "        body = ''.join(self._parts)\n"
            "        has_links = any('<li>' in p for p in self._parts)\n"
            "        if has_links: body = '<ul>' + body + '</ul>'\n"
            "        return f'<html><head><title>{self._title}</title></head><body>{body}</body></html>'\n"
        ),
        hints=['Each method returns self for fluent chaining.', 'build() assembles the final HTML.'],
    ))

    tasks.append(_task(
        "refactor_059", "refactoring", "hard",
        description=(
            "An EventBus manually dispatches events.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class EventBus:\n"
            "    def __init__(self): self.listeners = {}\n"
            "    def on(self, event_type, callback):\n"
            "        self.listeners.setdefault(event_type, []).append(callback)\n"
            "    def emit(self, event_type, data):\n"
            "        for cb in self.listeners.get(event_type, []): cb(data)\n"
            "    def off(self, event_type, callback):\n"
            "        if event_type in self.listeners:\n"
            "            self.listeners[event_type] = [c for c in self.listeners[event_type] if c != callback]\n"
            "```\n"

            "Refactor with a Signal class.\n"
        ),
        test_code=(
            "log = []\n"
            "bus = EventBus()\n"

            "@bus.connect('data')\n"
            "def on_data(payload): log.append(payload)\n"

            "bus.emit('data', {'value': 42})\n"
            "assert log == [{'value': 42}]\n"
            "bus.emit('data', {'value': 99})\n"
            "assert log == [{'value': 42}, {'value': 99}]\n"
        ),
        solution=(
            "class Signal:\n"
            "    def __init__(self): self._receivers = []\n"
            "    def connect(self, receiver): self._receivers.append(receiver); return receiver\n"
            "    def disconnect(self, receiver): self._receivers.remove(receiver)\n"
            "    def send(self, *a, **kw):\n"
            "        for r in self._receivers: r(*a, **kw)\n"

            "class EventBus:\n"
            "    def __init__(self): self._signals = {}\n"
            "    def _get_signal(self, et):\n"
            "        if et not in self._signals: self._signals[et] = Signal()\n"
            "        return self._signals[et]\n"
            "    def connect(self, et): return self._get_signal(et).connect\n"
            "    def emit(self, et, data):\n"
            "        if et in self._signals: self._signals[et].send(data)\n"
            "    def disconnect(self, et, cb):\n"
            "        if et in self._signals: self._signals[et].disconnect(cb)\n"
        ),
        hints=['Signal wraps a list of receivers.', 'connect returns a decorator.'],
    ))

    tasks.append(_task(
        "refactor_060", "refactoring", "hard",
        description=(
            "Configuration is a deeply nested dict.\n"

            "ORIGINAL:\n"
            "```python\n"
            "config = {\n"
            "    'database': {'host': 'localhost', 'port': 5432, 'pool': {'size': 10, 'timeout': 30}},\n"
            "    'cache': {'backend': 'redis', 'ttl': 3600}}\n"
            "def get_db_host(cfg): return cfg['database']['host']\n"
            "def get_pool_size(cfg): return cfg['database']['pool']['size']\n"
            "def get_cache_ttl(cfg): return cfg['cache']['ttl']\n"
            "```\n"

            "Refactor to use dataclasses.\n"
        ),
        test_code=(
            "c = AppConfig(\n"
            "    database=DBConfig(host='localhost', port=5432, pool=PoolConfig(size=10, timeout=30)),\n"
            "    cache=CacheConfig(backend='redis', ttl=3600))\n"
            "assert get_db_host(c) == 'localhost'\n"
            "assert get_pool_size(c) == 10\n"
            "assert get_cache_ttl(c) == 3600\n"
        ),
        solution=(
            "from dataclasses import dataclass\n"

            "@dataclass\n"
            "class PoolConfig:\n"
            "    size: int; timeout: int\n"

            "@dataclass\n"
            "class DBConfig:\n"
            "    host: str; port: int; pool: PoolConfig\n"

            "@dataclass\n"
            "class CacheConfig:\n"
            "    backend: str; ttl: int\n"

            "@dataclass\n"
            "class AppConfig:\n"
            "    database: DBConfig; cache: CacheConfig\n"

            "def get_db_host(cfg): return cfg.database.host\n"
            "def get_pool_size(cfg): return cfg.database.pool.size\n"
            "def get_cache_ttl(cfg): return cfg.cache.ttl\n"
        ),
        hints=['Create nested dataclasses.', 'Use dot notation instead of bracket access.'],
    ))

    tasks.append(_task(
        "refactor_061", "refactoring", "hard",
        description=(
            "A report generator has a huge if/elif for output formats.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def generate_report(data, fmt):\n"
            "    if fmt == 'csv':\n"
            "        return '\n'.join(','.join(str(v) for v in row) for row in data)\n"
            "    elif fmt == 'json':\n"
            "        import json; return json.dumps(data)\n"
            "    elif fmt == 'markdown':\n"
            "        header = '| ' + ' | '.join(str(i) for i in range(len(data[0]))) + ' |'\n"
            "        sep = '| ' + ' | '.join('---' for _ in data[0]) + ' |'\n"
            "        rows = ['| ' + ' | '.join(str(v) for v in row) + ' |' for row in data]\n"
            "        return '\n'.join([header, sep] + rows)\n"
            "    raise ValueError(f'Unknown format: {fmt}')\n"
            "```\n"

            "Refactor using the Strategy pattern.\n"
        ),
        test_code=(
            "data = [['a', 1], ['b', 2]]\n"
            "assert 'a,1' in generate_report(data, 'csv')\n"
            "import json; assert json.loads(generate_report(data, 'json')) == data\n"
            "md = generate_report(data, 'markdown')\n"
            "assert '| 0 | 1 |' in md\n"
            "try:\n"
            "    generate_report(data, 'yaml')\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
        solution=(
            "def _format_csv(data):\n"
            "    return '\\n'.join(','.join(str(v) for v in row) for row in data)\n"

            "def _format_json(data):\n"
            "    import json; return json.dumps(data)\n"

            "def _format_markdown(data):\n"
            "    header = '| ' + ' | '.join(str(i) for i in range(len(data[0]))) + ' |'\n"
            "    sep = '| ' + ' | '.join('---' for _ in data[0]) + ' |'\n"
            "    rows = ['| ' + ' | '.join(str(v) for v in row) + ' |' for row in data]\n"
            "    return '\\n'.join([header, sep] + rows)\n"

            "_FORMATS = {'csv': _format_csv, 'json': _format_json, 'markdown': _format_markdown}\n"

            "def generate_report(data, fmt):\n"
            "    fn = _FORMATS.get(fmt)\n"
            "    if fn is None: raise ValueError(f'Unknown format: {fmt}')\n"
            "    return fn(data)\n"
        ),
        hints=['Each format function handles one output type.', 'A dict maps format name to function.'],
    ))

    tasks.append(_task(
        "refactor_062", "refactoring", "hard",
        description=(
            "A function has 6 parameters that are always passed together.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def send_email(from_addr, to_addr, subject, body, cc=None, bcc=None):\n"
            "    msg = f'From: {from_addr}\nTo: {to_addr}\nSubject: {subject}\n'\n"
            "    if cc: msg += f'Cc: {cc}\n'\n"
            "    if bcc: msg += f'Bcc: {bcc}\n'\n"
            "    msg += f'\n{body}'\n"
            "    return msg\n"
            "```\n"

            "Create a dataclass EmailMessage and refactor.\n"
        ),
        test_code=(
            "msg = EmailMessage(from_addr='a@b.com', to_addr='c@d.com', subject='Hi', body='Hello')\n"
            "result = send_email(msg)\n"
            "assert 'From: a@b.com' in result\n"
            "assert 'To: c@d.com' in result\n"
            "assert 'Subject: Hi' in result\n"
            "assert 'Hello' in result\n"
            "msg2 = EmailMessage(from_addr='a@b.com', to_addr='c@d.com', subject='X', body='Y', cc='e@f.com')\n"
            "assert 'Cc: e@f.com' in send_email(msg2)\n"
        ),
        solution=(
            "from dataclasses import dataclass\n"
            "\n"
            "@dataclass\n"
            "class EmailMessage:\n"
            "    from_addr: str; to_addr: str; subject: str; body: str\n"
            "    cc: str = None; bcc: str = None\n"
            "\n"
            "def send_email(msg):\n"
            "    result = f'From: {msg.from_addr}\\nTo: {msg.to_addr}\\nSubject: {msg.subject}\\n'\n"
            "    if msg.cc: result += f'Cc: {msg.cc}\\n'\n"
            "    if msg.bcc: result += f'Bcc: {msg.bcc}\\n'\n"
            "    result += f'\\n{msg.body}'\n"
            "    return result\n"
        ),
        hints=['Group related parameters into a dataclass.', 'The function now accepts a single object.'],
    ))

    tasks.append(_task(
        "refactor_063", "refactoring", "hard",
        description=(
            "A caching decorator that also supports cache invalidation.\n"

            "ORIGINAL:\n"
            "```python\n"
            "_cache = {}\n"
            "def cached_computation(n):\n"
            "    if n in _cache: return _cache[n]\n"
            "    result = sum(i**2 for i in range(n))\n"
            "    _cache[n] = result\n"
            "    return result\n"

            "def invalidate_cache():\n"
            "    global _cache; _cache = {}\n"
            "```\n"

            "Refactor into a reusable Cache class.\n"
        ),
        test_code=(
            "c = Cache()\n"
            "@c.memoize\n"
            "def compute(n): return sum(i**2 for i in range(n))\n"

            "assert compute(100) == 328350\n"
            "assert compute(100) == 328350\n"
            "assert c.hits == 1\n"
            "c.clear()\n"
            "assert c.hits == 0\n"
            "assert compute(100) == 328350\n"
        ),
        solution=(
            "import functools\n"

            "class Cache:\n"
            "    def __init__(self): self._data = {}; self.hits = 0; self.misses = 0\n"
            "    def memoize(self, fn):\n"
            "        @functools.wraps(fn)\n"
            "        def wrapper(*args):\n"
            "            if args in self._data:\n"
            "                self.hits += 1; return self._data[args]\n"
            "            self.misses += 1\n"
            "            result = fn(*args)\n"
            "            self._data[args] = result\n"
            "            return result\n"
            "        return wrapper\n"
            "    def clear(self): self._data.clear(); self.hits = 0; self.misses = 0\n"
        ),
        hints=['Encapsulate cache data and stats in a class.', 'The memoize method returns a decorator.'],
    ))

    tasks.append(_task(
        "refactor_064", "refactoring", "hard",
        description=(
            "Multiple classes duplicate serialization logic.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class User:\n"
            "    def __init__(self, name, email): self.name = name; self.email = email\n"
            "    def to_dict(self): return {'name': self.name, 'email': self.email}\n"
            "    def to_json(self):\n"
            "        import json; return json.dumps(self.to_dict())\n"

            "class Product:\n"
            "    def __init__(self, name, price): self.name = name; self.price = price\n"
            "    def to_dict(self): return {'name': self.name, 'price': self.price}\n"
            "    def to_json(self):\n"
            "        import json; return json.dumps(self.to_dict())\n"
            "```\n"

            "Extract a Serializable mixin.\n"
        ),
        test_code=(
            "class User(Serializable):\n"
            "    def __init__(self, name, email): self.name = name; self.email = email\n"
            "    def to_dict(self): return {'name': self.name, 'email': self.email}\n"

            "class Product(Serializable):\n"
            "    def __init__(self, name, price): self.name = name; self.price = price\n"
            "    def to_dict(self): return {'name': self.name, 'price': self.price}\n"

            "u = User('Alice', 'a@b.com')\n"
            "assert u.to_dict() == {'name': 'Alice', 'email': 'a@b.com'}\n"
            "import json; assert json.loads(u.to_json()) == {'name': 'Alice', 'email': 'a@b.com'}\n"
            "p = Product('Widget', 9.99)\n"
            "assert p.to_dict() == {'name': 'Widget', 'price': 9.99}\n"
        ),
        solution=(
            "import json\n"

            "class Serializable:\n"
            "    def to_dict(self): raise NotImplementedError\n"
            "    def to_json(self): return json.dumps(self.to_dict())\n"
        ),
        hints=['Define a mixin with a default to_json method.', 'Subclasses only implement to_dict.'],
    ))

    tasks.append(_task(
        "refactor_065", "refactoring", "hard",
        description=(
            "A complex function mixes data fetching, transformation, and output.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def generate_user_report(db):\n"
            "    users = db.query('SELECT * FROM users')\n"
            "    active = [u for u in users if u['is_active']]\n"
            "    by_dept = {}\n"
            "    for u in active:\n"
            "        by_dept.setdefault(u['department'], []).append(u)\n"
            "    lines = []\n"
            "    for dept, members in sorted(by_dept.items()):\n"
            "        lines.append(f'== {dept} ==')\n"
            "        for m in members:\n"
            "            lines.append(f\"  {m['name']} ({m['email']})\")\n"
            "    return '\n'.join(lines)\n"
            "```\n"

            "Separate into fetch, transform, and render stages.\n"
        ),
        test_code=(
            "class FakeDB:\n"
            "    def query(self, q):\n"
            "        return [\n"
            "            {'name': 'Alice', 'email': 'a@b.com', 'department': 'Eng', 'is_active': True},\n"
            "            {'name': 'Bob', 'email': 'b@b.com', 'department': 'Sales', 'is_active': True},\n"
            "            {'name': 'Charlie', 'email': 'c@b.com', 'department': 'Eng', 'is_active': False}]\n"

            "result = generate_user_report(FakeDB())\n"
            "assert '== Eng ==' in result\n"
            "assert 'Alice (a@b.com)' in result\n"
            "assert 'Charlie' not in result\n"
        ),
        solution=(
            "from collections import defaultdict\n"

            "def _fetch_users(db):\n"
            "    return db.query('SELECT * FROM users')\n"

            "def _filter_active(users):\n"
            "    return [u for u in users if u['is_active']]\n"

            "def _group_by_department(users):\n"
            "    groups = defaultdict(list)\n"
            "    for u in users: groups[u['department']].append(u)\n"
            "    return groups\n"

            "def _render_report(groups):\n"
            "    lines = []\n"
            "    for dept, members in sorted(groups.items()):\n"
            "        lines.append(f'== {dept} ==')\n"
            "        for m in members:\n"
            "            lines.append(f\"  {m['name']} ({m['email']})\")\n"
            "    return '\\n'.join(lines)\n"

            "def generate_user_report(db):\n"
            "    users = _fetch_users(db)\n"
            "    active = _filter_active(users)\n"
            "    groups = _group_by_department(active)\n"
            "    return _render_report(groups)\n"
        ),
        hints=['Each stage is a pure function.', 'The main function orchestrates the pipeline.'],
    ))

    # ── EXPERT: 5 tasks ───────────────────────────────────────────

    tasks.append(_task(
        "refactor_066", "refactoring", "expert",
        description=(
            "A god class with 15 methods handles user management, permissions, and audit logging.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class UserManager:\n"
            "    def __init__(self): self.users = {}; self.audit_log = []; self.roles = {}\n"
            "    def create_user(self, name, email): ...\n"
            "    def delete_user(self, uid): ...\n"
            "    def update_user(self, uid, data): ...\n"
            "    def get_user(self, uid): ...\n"
            "    def assign_role(self, uid, role): ...\n"
            "    def remove_role(self, uid, role): ...\n"
            "    def has_permission(self, uid, perm): ...\n"
            "    def check_access(self, uid, resource): ...\n"
            "    def log_action(self, uid, action): ...\n"
            "    def get_audit_log(self, uid): ...\n"
            "    def export_users(self, fmt): ...\n"
            "    def import_users(self, data): ...\n"
            "    def reset_password(self, uid): ...\n"
            "    def deactivate_user(self, uid): ...\n"
            "    def get_stats(self): ...\n"
            "```\n"

            "Split into UserStore, PermissionService, AuditService, and ExportService.\n"
        ),
        test_code=(
            "store = UserStore()\n"
            "perms = PermissionService(store)\n"
            "audit = AuditService()\n"
            "exporter = ExportService(store)\n"

            "uid = store.create_user('Alice', 'a@b.com')\n"
            "assert store.get_user(uid)['name'] == 'Alice'\n"
            "perms.assign_role(uid, 'admin')\n"
            "assert perms.has_permission(uid, 'read') is True\n"
            "audit.log_action(uid, 'created')\n"
            "assert len(audit.get_audit_log(uid)) == 1\n"
            "assert 'Alice' in exporter.export_csv()\n"
        ),
        solution=(
            "class UserStore:\n"
            "    def __init__(self): self._users = {}; self._next_id = 1\n"
            "    def create_user(self, name, email):\n"
            "        uid = self._next_id; self._next_id += 1\n"
            "        self._users[uid] = {'id': uid, 'name': name, 'email': email, 'active': True}\n"
            "        return uid\n"
            "    def get_user(self, uid): return self._users.get(uid)\n"
            "    def update_user(self, uid, data):\n"
            "        if uid in self._users: self._users[uid].update(data)\n"
            "    def delete_user(self, uid): self._users.pop(uid, None)\n"
            "    def get_all(self): return list(self._users.values())\n"

            "class PermissionService:\n"
            "    _ROLE_PERMS = {'admin': {'read', 'write', 'delete', 'manage'}, 'user': {'read', 'write'}}\n"
            "    def __init__(self, store): self._store = store; self._roles = {}\n"
            "    def assign_role(self, uid, role): self._roles[uid] = role\n"
            "    def remove_role(self, uid): self._roles.pop(uid, None)\n"
            "    def has_permission(self, uid, perm):\n"
            "        role = self._roles.get(uid, 'user')\n"
            "        return perm in self._ROLE_PERMS.get(role, {'read', 'write'})\n"

            "class AuditService:\n"
            "    def __init__(self): self._log = []\n"
            "    def log_action(self, uid, action): self._log.append({'uid': uid, 'action': action})\n"
            "    def get_audit_log(self, uid): return [e for e in self._log if e['uid'] == uid]\n"

            "class ExportService:\n"
            "    def __init__(self, store): self._store = store\n"
            "    def export_csv(self):\n"
            "        return '\\n'.join(f\"{u['name']},{u['email']}\" for u in self._store.get_all())\n"
        ),
        hints=['Identify cohesive groups of methods.', 'Each class has a single responsibility.'],
    ))

    tasks.append(_task(
        "refactor_067", "refactoring", "expert",
        description=(
            "A pipeline framework that reads config, processes data, and writes output, all tangled.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def run_pipeline(config_path):\n"
            "    with open(config_path) as f: config = json.load(f)\n"
            "    with open(config['source']) as f: data = json.load(f)\n"
            "    transform = config.get('transform', 'identity')\n"
            "    if transform == 'uppercase':\n"
            "        data = [{k: v.upper() if isinstance(v, str) else v for k, v in r.items()} for r in data]\n"
            "    elif transform == 'filter_nulls':\n"
            "        data = [{k: v for k, v in r.items() if v is not None} for r in data]\n"
            "    elif transform == 'sort':\n"
            "        data = sorted(data, key=lambda r: list(r.values())[0])\n"
            "    with open(config['destination'], 'w') as f: json.dump(data, f)\n"
            "    return len(data)\n"
            "```\n"

            "Refactor into a Pipeline class with pluggable stages.\n"
        ),
        test_code=(
            "import tempfile, os, json\n"
            "src = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)\n"
            "json.dump([{'name': 'alice'}, {'name': 'bob'}], src); src.close()\n"
            "dst = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False); dst.close()\n"
            "config = {'source': src.name, 'destination': dst.name, 'transform': 'uppercase'}\n"
            "cfg_path = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)\n"
            "json.dump(config, cfg_path); cfg_path.close()\n"

            "pipeline = Pipeline(config_path=cfg_path.name)\n"
            "pipeline.add_stage(UpperCaseStage())\n"
            "count = pipeline.run()\n"
            "assert count == 2\n"
            "with open(dst.name) as f: result = json.load(f)\n"
            "assert result[0]['name'] == 'ALICE'\n"
            "os.unlink(src.name); os.unlink(dst.name); os.unlink(cfg_path.name)\n"
        ),
        solution=(
            "import json\n"

            "class Stage:\n"
            "    def process(self, data): raise NotImplementedError\n"

            "class UpperCaseStage(Stage):\n"
            "    def process(self, data):\n"
            "        return [{k: v.upper() if isinstance(v, str) else v for k, v in row.items()} for row in data]\n"

            "class FilterNullsStage(Stage):\n"
            "    def process(self, data):\n"
            "        return [{k: v for k, v in row.items() if v is not None} for row in data]\n"

            "class SortStage(Stage):\n"
            "    def __init__(self, key=None): self._key = key\n"
            "    def process(self, data):\n"
            "        key = self._key or (lambda r: list(r.values())[0])\n"
            "        return sorted(data, key=key)\n"

            "class Pipeline:\n"
            "    def __init__(self, config_path):\n"
            "        with open(config_path) as f: self._config = json.load(f)\n"
            "        self._stages = []\n"
            "    def add_stage(self, stage): self._stages.append(stage); return self\n"
            "    def run(self):\n"
            "        with open(self._config['source']) as f: data = json.load(f)\n"
            "        for stage in self._stages: data = stage.process(data)\n"
            "        with open(self._config['destination'], 'w') as f: json.dump(data, f)\n"
            "        return len(data)\n"
        ),
        hints=['Define a Stage base class with a process method.', 'Pipeline reads config, loads data, runs stages, writes output.'],
    ))

    tasks.append(_task(
        "refactor_068", "refactoring", "expert",
        description=(
            "A parser that handles multiple formats using nested if/elif with regex.\n"

            "ORIGINAL:\n"
            "```python\n"
            "import re\n"
            "def parse_entry(line):\n"
            "    m = re.match(r'^(\d{4})-(\d{2})-(\d{2})\s+(\w+)\s+(.*)', line)\n"
            "    if m:\n"
            "        return {'type': 'log', 'date': f'{m.group(1)}-{m.group(2)}-{m.group(3)}',\n"
            "                'level': m.group(4), 'message': m.group(5)}\n"
            "    m = re.match(r'^(\w+):(\d+)\s+(.*)', line)\n"
            "    if m:\n"
            "        return {'type': 'net', 'host': m.group(1), 'port': int(m.group(2)), 'msg': m.group(3)}\n"
            "    m = re.match(r'^\[(\w+)\]\s+(.*)', line)\n"
            "    if m:\n"
            "        return {'type': 'event', 'name': m.group(1), 'data': m.group(2)}\n"
            "    return {'type': 'unknown', 'raw': line}\n"
            "```\n"

            "Refactor using the Strategy pattern with registered parsers.\n"
        ),
        test_code=(
            "assert parse_entry('2024-01-01 12:00 INFO started')['type'] == 'log'\n"
            "assert parse_entry('server:8080 connected')['type'] == 'net'\n"
            "assert parse_entry('[click] button pressed')['type'] == 'event'\n"
            "assert parse_entry('random text')['type'] == 'unknown'\n"
        ),
        solution=(
            "import re\n"

            "class LogParser:\n"
            "    pattern = re.compile(r'^(\\d{4})-(\\d{2})-(\\d{2})\\s+\\S+\\s+(\\w+)\\s+(.*)')\n"
            "    def parse(self, line):\n"
            "        m = self.pattern.match(line)\n"
            "        if m:\n"
            "            return {'type': 'log', 'date': f'{m.group(1)}-{m.group(2)}-{m.group(3)}',\n"
            "                    'level': m.group(4), 'message': m.group(5)}\n"

            "class NetParser:\n"
            "    pattern = re.compile(r'^(\w+):(\d+)\s+(.*)')\n"
            "    def parse(self, line):\n"
            "        m = self.pattern.match(line)\n"
            "        if m:\n"
            "            return {'type': 'net', 'host': m.group(1), 'port': int(m.group(2)), 'msg': m.group(3)}\n"

            "class EventParser:\n"
            "    pattern = re.compile(r'^\[(\w+)\]\s+(.*)')\n"
            "    def parse(self, line):\n"
            "        m = self.pattern.match(line)\n"
            "        if m:\n"
            "            return {'type': 'event', 'name': m.group(1), 'data': m.group(2)}\n"

            "_PARSERS = [LogParser(), NetParser(), EventParser()]\n"

            "def parse_entry(line):\n"
            "    for parser in _PARSERS:\n"
            "        result = parser.parse(line)\n"
            "        if result: return result\n"
            "    return {'type': 'unknown', 'raw': line}\n"
        ),
        hints=['Each parser class handles one format.', 'The main function tries each parser in order.'],
    ))

    tasks.append(_task(
        "refactor_069", "refactoring", "expert",
        description=(
            "A workflow engine that chains steps with error handling, logging, and rollback.\n"

            "ORIGINAL:\n"
            "```python\n"
            "class Workflow:\n"
            "    def __init__(self): self.steps = []\n"
            "    def add_step(self, name, fn): self.steps.append((name, fn))\n"
            "    def run(self, context):\n"
            "        executed = []\n"
            "        for name, fn in self.steps:\n"
            "            try:\n"
            "                result = fn(context)\n"
            "                context.update(result)\n"
            "                executed.append(name)\n"
            "            except Exception as e:\n"
            "                for step_name in reversed(executed):\n"
            "                    print(f'Rolling back {step_name}')\n"
            "                raise\n"
            "        return context\n"
            "```\n"

            "Refactor into a Step class hierarchy with before/after hooks.\n"
        ),
        test_code=(
            "class ValidateStep(Step):\n"
            "    def __init__(self, name, validator): super().__init__(name); self._validator = validator\n"
            "    def execute(self, ctx):\n"
            "        if not self._validator(ctx): raise ValueError(f'{self._name} validation failed')\n"
            "        return {}\n"

            "class TransformStep(Step):\n"
            "    def __init__(self, name, fn): super().__init__(name); self._fn = fn\n"
            "    def execute(self, ctx): return self._fn(ctx)\n"

            "wf = Workflow()\n"
            "wf.add_step(ValidateStep('check', lambda ctx: 'data' in ctx))\n"
            "wf.add_step(TransformStep('double', lambda ctx: {'result': ctx['data'] * 2}))\n"
            "result = wf.run({'data': 5})\n"
            "assert result == {'data': 5, 'result': 10}\n"
        ),
        solution=(
            "class Step:\n"
            "    def __init__(self, name): self._name = name\n"
            "    def execute(self, ctx): raise NotImplementedError\n"
            "    def rollback(self, ctx): pass\n"

            "class Workflow:\n"
            "    def __init__(self): self._steps = []\n"
            "    def add_step(self, step): self._steps.append(step); return self\n"
            "    def run(self, context):\n"
            "        executed = []\n"
            "        for step in self._steps:\n"
            "            try:\n"
            "                result = step.execute(context)\n"
            "                context.update(result)\n"
            "                executed.append(step)\n"
            "            except Exception:\n"
            "                for s in reversed(executed):\n"
            "                    s.rollback(context)\n"
            "                raise\n"
            "        return context\n"
        ),
        hints=['Define a Step base class with execute and rollback.', 'Each step type implements its own logic.'],
    ))

    tasks.append(_task(
        "refactor_070", "refactoring", "expert",
        description=(
            "A data processing system with deeply nested conditionals handling multiple data sources, formats, and transformations.\n"

            "ORIGINAL:\n"
            "```python\n"
            "def process_data(source_type, data, options):\n"
            "    if source_type == 'csv':\n"
            "        rows = [line.split(',') for line in data.strip().split('\n')]\n"
            "        if options.get('header'):\n"
            "            header = rows[0]; rows = rows[1:]\n"
            "        else:\n"
            "            header = [f'col{i}' for i in range(len(rows[0]))]\n"
            "        result = [dict(zip(header, row)) for row in rows]\n"
            "        if options.get('type_cast'):\n"
            "            for row in result:\n"
            "                for k, v in row.items():\n"
            "                    try: row[k] = int(v)\n"
            "                    except ValueError:\n"
            "                        try: row[k] = float(v)\n"
            "                        except ValueError: pass\n"
            "        if options.get('filter'):\n"
            "            result = [r for r in result if options['filter'](r)]\n"
            "        if options.get('sort_by'):\n"
            "            result = sorted(result, key=lambda r: r[options['sort_by']])\n"
            "        return result\n"
            "    elif source_type == 'json':\n"
            "        import json\n"
            "        result = json.loads(data)\n"
            "        if options.get('filter'):\n"
            "            result = [r for r in result if options['filter'](r)]\n"
            "        if options.get('sort_by'):\n"
            "            result = sorted(result, key=lambda r: r[options['sort_by']])\n"
            "        return result\n"
            "    raise ValueError(f'Unknown source: {source_type}')\n"
            "```\n"

            "Refactor into Source, Parser, and Pipeline components.\n"
        ),
        test_code=(
            "csv_data = 'name,age\\nAlice,30\\nBob,25'\n"
            "result = process_data('csv', csv_data, {'header': True, 'sort_by': 'name', 'type_cast': True})\n"
            "assert result == [{'name': 'Alice', 'age': 30}, {'name': 'Bob', 'age': 25}]\n"
            "json_data = '[{\"name\": \"Charlie\", \"age\": 35}, {\"name\": \"Diana\", \"age\": 28}]'\n"
            "result = process_data('json', json_data, {'sort_by': 'name'})\n"
            "assert result == [{'name': 'Charlie', 'age': 35}, {'name': 'Diana', 'age': 28}]\n"
        ),
        solution=(
            "import json\n"

            "class Parser:\n"
            "    def parse(self, data, options): raise NotImplementedError\n"

            "class CSVParser(Parser):\n"
            "    def parse(self, data, options):\n"
            "        rows = [line.split(',') for line in data.strip().split('\\n')]\n"
            "        header = rows[0] if options.get('header') else [f'col{i}' for i in range(len(rows[0]))]\n"
            "        rows = rows[1:] if options.get('header') else rows\n"
            "        result = [dict(zip(header, row)) for row in rows]\n"
            "        if options.get('type_cast'):\n"
            "            for row in result:\n"
            "                for k, v in row.items():\n"
            "                    try: row[k] = int(v)\n"
            "                    except ValueError:\n"
            "                        try: row[k] = float(v)\n"
            "                        except ValueError: pass\n"
            "        return result\n"

            "class JSONParser(Parser):\n"
            "    def parse(self, data, options):\n"
            "        return json.loads(data)\n"

            "_PARSERS = {'csv': CSVParser(), 'json': JSONParser()}\n"

            "def process_data(source_type, data, options):\n"
            "    parser = _PARSERS.get(source_type)\n"
            "    if parser is None: raise ValueError(f'Unknown source: {source_type}')\n"
            "    result = parser.parse(data, options)\n"
            "    if options.get('filter'):\n"
            "        result = [r for r in result if options['filter'](r)]\n"
            "    if options.get('sort_by'):\n"
            "        result = sorted(result, key=lambda r: r[options['sort_by']])\n"
            "    return result\n"
        ),
        hints=['Each parser handles one data format.', 'Common operations (filter, sort) are applied after parsing.'],
    ))

    return tasks
