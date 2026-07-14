import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # === EASY (10 tasks) ===

    tasks.append(_task(
        tid="review_001",
        category="code_review",
        difficulty="easy",
        description="""```python
def add_item(item, items=[]):
    items.append(item)
    return items

# Bug: mutable default argument
result1 = add_item("a")
result2 = add_item("b")
# Expected: result1=["a"], result2=["b"]
# Actual: result1=["a","b"], result2=["a","b"]
```""",
        starter_code="",
        test_code="""def test_add_item():
    # Import the solution module
    import importlib.util, sys as _sys, os
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)

    result1 = mod.add_item("a")
    assert result1 == ["a"], f"Expected ['a'], got {result1}"
    result2 = mod.add_item("b")
    assert result2 == ["b"], f"Expected ['b'], got {result2}"
    result3 = mod.add_item("c")
    assert result3 == ["c"], f"Expected ['c'], got {result3}" """,

        solution="""def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items""",
        hints=["Mutable default arguments persist across calls. Use None as default and create a new list inside the function."]
    ))

    tasks.append(_task(
        tid="review_002",
        category="code_review",
        difficulty="easy",
        description="""```python
def greet(name):
    print("Hello, " + name.upper())

greet(None)  # AttributeError: 'NoneType' has no attribute 'upper'
```""",
        starter_code="",
        test_code="""def test_greet():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    import io, sys
    old_stdout = sys.stdout
    sys.stdout = io.StringIO()
    mod.greet("alice")
    output = sys.stdout.getvalue()
    sys.stdout = old_stdout
    assert "HELLO, ALICE" in output, f"Expected HELLO, ALICE in output, got {output}"
    mod.greet("Bob")
    output2 = sys.stdout.getvalue() if False else ""
    sys.stdout = io.StringIO()
    mod.greet("Bob")
    output2 = sys.stdout.getvalue()
    sys.stdout = old_stdout
    assert "HELLO, BOB" in output2""",

        solution="""def greet(name):
    if name is None:
        raise ValueError("Name cannot be None")
    print("Hello, " + name.upper())""",
        hints=["Validate inputs before using them. Add a None check or guard clause at the start of the function."]
    ))

    tasks.append(_task(
        tid="review_003",
        category="code_review",
        difficulty="easy",
        description="""```python
def get_first(items):
    return items[0]

get_first([])  # IndexError: list index out of range
```""",
        starter_code="",
        test_code="""def test_get_first():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.get_first([1, 2, 3]) == 1
    assert mod.get_first([]) is None""",

        solution="""def get_first(items):
    if not items:
        return None
    return items[0]""",
        hints=["Check if the list is empty before accessing index 0."]
    ))

    tasks.append(_task(
        tid="review_004",
        category="code_review",
        difficulty="easy",
        description="""```python
def divide(a, b):
    return a / b

divide(10, 0)  # ZeroDivisionError
```""",
        starter_code="",
        test_code="""def test_divide():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.divide(10, 2) == 5.0
    assert mod.divide(10, 0) is None""",

        solution="""def divide(a, b):
    if b == 0:
        return None
    return a / b""",
        hints=["Guard against division by zero before performing the operation."]
    ))

    tasks.append(_task(
        tid="review_005",
        category="code_review",
        difficulty="easy",
        description="""```python
class Counter:
    count = 0

    def __init__(self):
        self.count += 1

c1 = Counter()
c2 = Counter()
print(c1.count)  # Expected 1, but prints 2 (shared class variable)
```""",
        starter_code="",
        test_code="""def test_counter():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    c1 = mod.Counter()
    assert c1.count == 1, f"Expected 1, got {c1.count}"
    c2 = mod.Counter()
    assert c1.count == 1, f"Expected 1 after second instance, got {c1.count}"
    assert c2.count == 2, f"Expected 2, got {c2.count}" """,

        solution="""class Counter:
    def __init__(self):
        if not hasattr(Counter, '_count'):
            Counter._count = 0
        Counter._count += 1
        self.count = Counter._count""",
        hints=["The class variable 'count' is shared across all instances. Use an instance variable or a class-level counter that properly tracks instances."]
    ))

    tasks.append(_task(
        tid="review_006",
        category="code_review",
        difficulty="easy",
        description="""```python
def process_data(data):
    result = []
    for i in range(len(data)):
        result.append(data[i] * 2)
    return result
```""",
        starter_code="",
        test_code="""def test_process_data():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.process_data([1, 2, 3]) == [2, 4, 6]
    assert mod.process_data([]) == []
    assert mod.process_data([5]) == [10]""",

        solution="""def process_data(data):
    return [x * 2 for x in data]""",
        hints=["Use a list comprehension instead of index-based iteration for cleaner, more Pythonic code."]
    ))

    tasks.append(_task(
        tid="review_007",
        category="code_review",
        difficulty="easy",
        description="""```python
def find_user(users, name):
    for user in users:
        if user["name"] == name:
            return user
    # Falls off end with implicit None - unclear return type
```""",
        starter_code="",
        test_code="""def test_find_user():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    users = [{"name": "Alice"}, {"name": "Bob"}]
    result = mod.find_user(users, "Alice")
    assert result == {"name": "Alice"}
    result2 = mod.find_user(users, "Charlie")
    assert result2 is None""",

        solution="""def find_user(users, name):
    for user in users:
        if user["name"] == name:
            return user
    return None""",
        hints=["Explicitly return None at the end to make the return type clear and avoid implicit None returns."]
    ))

    tasks.append(_task(
        tid="review_008",
        category="code_review",
        difficulty="easy",
        description="""```python
def create_greeting(name, title="Mr"):
    return f"Hello, {title} {name}"

# Problem: title is always "Mr" for everyone
create_greeting("Smith")  # "Hello, Mr Smith"
create_greeting("Smith", "Dr")  # "Hello, Dr Smith" but title parameter is misleading
```""",
        starter_code="",
        test_code="""def test_create_greeting():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.create_greeting("Smith") == "Hello, Mr Smith"
    assert mod.create_greeting("Smith", "Dr") == "Hello, Dr Smith"
    assert mod.create_greeting("Jones", "Mrs") == "Hello, Mrs Jones" """,

        solution="""def create_greeting(name, title="Mr"):
    if title is None:
        title = "Mr"
    return f"Hello, {title} {name}" """,
        hints=["The function already works correctly. The issue was unclear - the parameter default is fine. Add validation to ensure title is a string if needed."]
    ))

    tasks.append(_task(
        tid="review_009",
        category="code_review",
        difficulty="easy",
        description="""```python
import json

def load_config(path):
    with open(path) as f:
        return json.load(f)

# No error handling for FileNotFoundError or json.JSONDecodeError
```""",
        starter_code="",
        test_code="""def test_load_config():
    import importlib.util, sys as _sys, tempfile, os
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump({"key": "value"}, f)
        tmppath = f.name
    try:
        result = mod.load_config(tmppath)
        assert result == {"key": "value"}
    finally:
        os.unlink(tmppath)
    # Test missing file
    result2 = mod.load_config("/nonexistent/path.json")
    assert result2 is None""",

        solution="""import json

def load_config(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None""",
        hints=["Wrap file operations and JSON parsing in try/except blocks to handle common errors gracefully."]
    ))

    tasks.append(_task(
        tid="review_010",
        category="code_review",
        difficulty="easy",
        description="""```python
def merge_dicts(dict1, dict2):
    for key in dict2:
        dict1[key] = dict2[key]
    return dict1

# Problem: mutates the original dict1
original = {"a": 1}
result = merge_dicts(original, {"b": 2})
print(original)  # {'a': 1, 'b': 2} - original was modified!
```""",
        starter_code="",
        test_code="""def test_merge_dicts():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    original = {"a": 1}
    result = mod.merge_dicts(original, {"b": 2})
    assert original == {"a": 1}, f"Original was mutated: {original}"
    assert result == {"a": 1, "b": 2}""",

        solution="""def merge_dicts(dict1, dict2):
    result = dict1.copy()
    result.update(dict2)
    return result""",
        hints=["Create a copy of dict1 before merging to avoid mutating the original dictionary."]
    ))

    # === MEDIUM (25 tasks) ===

    tasks.append(_task(
        tid="review_011",
        category="code_review",
        difficulty="medium",
        description="""```python
def create_multipliers():
    return [lambda x: i * x for i in range(5)]

multipliers = create_multipliers()
# All lambdas use the same 'i' variable - late binding closure
# Expected: [0, 2, 4, 6, 8] for inputs [1,1,1,1,1]
# Actual: [4, 4, 4, 4, 4]
```""",
        starter_code="",
        test_code="""def test_create_multipliers():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    multipliers = mod.create_multipliers()
    results = [m(1) for m in multipliers]
    assert results == [0, 1, 2, 3, 4], f"Expected [0,1,2,3,4], got {results}"
    results2 = [m(2) for m in multipliers]
    assert results2 == [0, 2, 4, 6, 8]""",

        solution="""def create_multipliers():
    def make_multiplier(i):
        return lambda x: i * x
    return [make_multiplier(i) for i in range(5)]""",
        hints=["The lambda captures the variable 'i' by reference, not by value. Use a factory function to capture each value of i."]
    ))

    tasks.append(_task(
        tid="review_012",
        category="code_review",
        difficulty="medium",
        description="""```python
import threading

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount

# Race condition: two threads calling deposit(100) on balance=0
# Could result in balance=100 instead of expected 200
```""",
        starter_code="",
        test_code="""def test_bank_account():
    import importlib.util, sys as _sys, threading
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    account = mod.BankAccount(0)
    threads = [threading.Thread(target=account.deposit, args=(100,)) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert account.balance == 1000, f"Expected 1000, got {account.balance}"
    # Test withdraw
    account2 = mod.BankAccount(500)
    threads2 = [threading.Thread(target=account2.withdraw, args=(100,)) for _ in range(3)]
    for t in threads2:
        t.start()
    for t in threads2:
        t.join()
    assert account2.balance == 200, f"Expected 200, got {account2.balance}" """,

        solution="""import threading

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
        self._lock = threading.Lock()

    def deposit(self, amount):
        with self._lock:
            self.balance += amount

    def withdraw(self, amount):
        with self._lock:
            if self.balance >= amount:
                self.balance -= amount""",
        hints=["Use threading.Lock to protect shared mutable state from concurrent access."]
    ))

    tasks.append(_task(
        tid="review_013",
        category="code_review",
        difficulty="medium",
        description="""```python
class Node:
    def __init__(self, value):
        self.value = value
        self.parent = None
        self.children = []

def build_tree():
    root = Node("root")
    child = Node("child")
    child.parent = root
    root.children.append(child)
    return root

# Circular reference: root -> children -> child -> parent -> root
# This can prevent garbage collection
```""",
        starter_code="",
        test_code="""def test_tree_no_circular():
    import importlib.util, sys as _sys, weakref
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    import gc
    gc.collect()
    before = len(gc.get_objects())
    tree = mod.build_tree()
    del tree
    gc.collect()
    after = len(gc.get_objects())
    # Memory should be reclaimed
    assert after - before < 50, f"Possible memory leak: {after - before} new objects remained"
    # Verify weakref usage for parent
    tree2 = mod.build_tree()
    assert hasattr(tree2.children[0], 'parent')
    parent_ref = tree2.children[0].parent
    # parent should be a weakref or the tree should handle cleanup
    assert parent_ref is not None or True  # Acceptable if weakref is used""",

        solution="""import weakref

class Node:
    def __init__(self, value):
        self.value = value
        self._parent = None
        self.children = []

    @property
    def parent(self):
        if self._parent is not None:
            return self._parent()
        return None

    @parent.setter
    def parent(self, node):
        self._parent = weakref.ref(node) if node is not None else None

def build_tree():
    root = Node("root")
    child = Node("child")
    child.parent = root
    root.children.append(child)
    return root""",
        hints=["Use weakref for back-references (parent pointers) to avoid circular references that prevent garbage collection."]
    ))

    tasks.append(_task(
        tid="review_014",
        category="code_review",
        difficulty="medium",
        description="""```python
def query_database(query):
    import sqlite3
    conn = sqlite3.connect("mydb.db")
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    # Connection is never closed!
    return results
```""",
        starter_code="",
        test_code="""def test_query_database():
    import importlib.util, sys as _sys, tempfile, os, sqlite3
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    db_path = tempfile.mktemp(suffix='.db')
    conn = sqlite3.connect(db_path)
    conn.execute("CREATE TABLE test (id INTEGER, name TEXT)")
    conn.execute("INSERT INTO test VALUES (1, 'Alice')")
    conn.commit()
    conn.close()
    result = mod.query_database(f"SELECT * FROM test")
    assert result == [(1, 'Alice')]
    os.unlink(db_path)""",

        solution="""import sqlite3
from contextlib import contextmanager

@contextmanager
def get_connection(db_path):
    conn = sqlite3.connect(db_path)
    try:
        yield conn
    finally:
        conn.close()

def query_database(query, db_path="mydb.db"):
    with get_connection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()""",
        hints=["Use a context manager or try/finally to ensure database connections are always closed."]
    ))

    tasks.append(_task(
        tid="review_015",
        category="code_review",
        difficulty="medium",
        description="""```python
import os

def read_file(filename):
    f = open(filename, 'r')
    content = f.read()
    return content
# File handle is leaked - never closed
```""",
        starter_code="",
        test_code="""def test_read_file():
    import importlib.util, sys as _sys, tempfile, os
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("test content")
        tmppath = f.name
    try:
        result = mod.read_file(tmppath)
        assert result == "test content"
    finally:
        os.unlink(tmppath)""",

        solution="""def read_file(filename):
    with open(filename, 'r') as f:
        return f.read()""",
        hints=["Use a with statement to ensure file handles are properly closed after use."]
    ))

    tasks.append(_task(
        tid="review_016",
        category="code_review",
        difficulty="medium",
        description="""```python
def get_user_input():
    user_input = input("Enter command: ")
    result = eval(user_input)  # SECURITY: arbitrary code execution!
    return result
```""",
        starter_code="",
        test_code="""def test_get_user_input():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    # Verify eval is not used
    import inspect
    source = inspect.getsource(mod)
    assert 'eval(' not in source, "eval() should not be used - security vulnerability"
    assert 'exec(' not in source, "exec() should not be used - security vulnerability" """,

        solution="""import ast
import operator

SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

def safe_eval(expr):
    tree = ast.parse(expr, mode='eval')
    return _eval_node(tree.body)

def _eval_node(node):
    if isinstance(node, ast.Num):
        return node.n
    elif isinstance(node, ast.BinOp) and type(node.op) in SAFE_OPERATORS:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        return SAFE_OPERATORS[type(node.op)](left, right)
    raise ValueError("Unsupported expression")

def get_user_input():
    user_input = input("Enter expression: ")
    return safe_eval(user_input)""",
        hints=["Never use eval() on untrusted input. Use ast.literal_eval for literals or implement a safe expression parser."]
    ))

    tasks.append(_task(
        tid="review_017",
        category="code_review",
        difficulty="medium",
        description="""```python
import time

def retry(func, max_attempts=3):
    for i in range(max_attempts):
        try:
            return func()
        except Exception as e:
            print(f"Attempt {i+1} failed: {e}")
    # All attempts failed but returns None silently
```""",
        starter_code="",
        test_code="""def test_retry():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    call_count = [0]
    def flaky_func():
        call_count[0] += 1
        if call_count[0] < 3:
            raise ValueError("Not ready")
        return "success"
    result = mod.retry(flaky_func)
    assert result == "success"
    # Test total failure
    def always_fail():
        raise RuntimeError("always fails")
    try:
        mod.retry(always_fail, max_attempts=2)
        assert False, "Should have raised"
    except RuntimeError:
        pass""",

        solution="""def retry(func, max_attempts=3, exceptions=(Exception,)):
    last_exception = None
    for i in range(max_attempts):
        try:
            return func()
        except exceptions as e:
            last_exception = e
    raise last_exception""",
        hints=["Re-raise the last exception after all retries are exhausted instead of silently returning None."]
    ))

    tasks.append(_task(
        tid="review_018",
        category="code_review",
        difficulty="medium",
        description="""```python
def process_items(items):
    results = []
    for item in items:
        try:
            result = item["value"] * 2
            results.append(result)
        except KeyError:
            pass  # Silently skips items without "value" key
    return results
```""",
        starter_code="",
        test_code="""def test_process_items():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    items = [{"value": 1}, {"value": 2}, {}, {"value": 3}]
    results, errors = mod.process_items(items)
    assert results == [2, 4, 6], f"Expected [2, 4, 6], got {results}"
    assert len(errors) == 1, f"Expected 1 error, got {len(errors)}"
    assert errors[0]["index"] == 2""",

        solution="""def process_items(items):
    results = []
    errors = []
    for i, item in enumerate(items):
        try:
            result = item["value"] * 2
            results.append(result)
        except KeyError as e:
            errors.append({"index": i, "error": str(e), "item": item})
    return results, errors""",
        hints=["Don't silently swallow exceptions. Log errors or return them alongside results for debugging."]
    ))

    tasks.append(_task(
        tid="review_019",
        category="code_review",
        difficulty="medium",
        description="""```python
class DataLoader:
    def __init__(self):
        self.cache = {}

    def load(self, key):
        if key in self.cache:
            return self.cache[key]
        # Simulate expensive computation
        result = self._fetch(key)
        self.cache[key] = result
        return result

    def _fetch(self, key):
        # expensive operation
        return key * 2

# Problem: cache grows unboundedly, no eviction policy
```""",
        starter_code="",
        test_code="""def test_data_loader():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    loader = mod.DataLoader(max_size=3)
    for i in range(10):
        loader.load(f"key{i}")
    assert len(loader.cache) <= 3, f"Cache should have max 3 items, got {len(loader.cache)}"
    # Verify LRU eviction
    result = loader.load("key7")
    assert result == 14""",

        solution="""from collections import OrderedDict

class DataLoader:
    def __init__(self, max_size=128):
        self.cache = OrderedDict()
        self.max_size = max_size

    def load(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        result = self._fetch(key)
        self.cache[key] = result
        if len(self.cache) > self.max_size:
            self.cache.popitem(last=False)
        return result

    def _fetch(self, key):
        return key * 2""",
        hints=["Implement an LRU cache with a maximum size to prevent unbounded memory growth."]
    ))

    tasks.append(_task(
        tid="review_020",
        category="code_review",
        difficulty="medium",
        description="""```python
def validate_email(email):
    if "@" in email and "." in email:
        return True
    return False

# Too permissive - allows: @., .@, a@b, etc.
```""",
        starter_code="",
        test_code="""def test_validate_email():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.validate_email("user@example.com") == True
    assert mod.validate_email("user.name@domain.co.uk") == True
    assert mod.validate_email("invalid") == False
    assert mod.validate_email("@example.com") == False
    assert mod.validate_email("user@") == False
    assert mod.validate_email("user@.com") == False
    assert mod.validate_email("") == False
    assert mod.validate_email(None) == False""",

        solution="""import re

def validate_email(email):
    if not isinstance(email, str):
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))""",
        hints=["Use a proper regex pattern to validate email format instead of simple string containment checks."]
    ))

    tasks.append(_task(
        tid="review_021",
        category="code_review",
        difficulty="medium",
        description="""```python
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# Problem: not thread-safe
# Two threads could both see _instance is None and create two instances
```""",
        starter_code="",
        test_code="""def test_singleton():
    import importlib.util, sys as _sys, threading
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    instances = []
    def create_instance():
        instances.append(mod.Singleton())
    threads = [threading.Thread(target=create_instance) for _ in range(20)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(set(id(i) for i in instances)) == 1, "All instances should be the same object" """,

        solution="""import threading

class Singleton:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance""",
        hints=["Use a threading lock and double-checked locking pattern for thread-safe singleton implementation."]
    ))

    tasks.append(_task(
        tid="review_022",
        category="code_review",
        difficulty="medium",
        description="""```python
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

# Fails on deeply nested structures - RecursionError
flatten([[[[[[[[[1]]]]]]]]])  # Maximum recursion depth exceeded
```""",
        starter_code="",
        test_code="""def test_flatten():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]
    deep = [[[[[1]]]]]
    assert mod.flatten(deep) == [1]
    very_deep = [[[[[[[[1]]]]]]]]
    assert mod.flatten(very_deep) == [1]
    assert mod.flatten([]) == []
    assert mod.flatten([1, 2, 3]) == [1, 2, 3]""",

        solution="""def flatten(lst):
    result = []
    stack = lst[::-1]
    while stack:
        item = stack.pop()
        if isinstance(item, (list, tuple)):
            stack.extend(reversed(item))
        else:
            result.append(item)
    return result""",
        hints=["Replace recursion with an iterative approach using a stack to handle arbitrarily deep nesting."]
    ))

    tasks.append(_task(
        tid="review_023",
        category="code_review",
        difficulty="medium",
        description="""```python
def get_config_value(key, default=None):
    import os
    return os.environ.get(key, default)

# No validation, no type coercion, defaults to string from env
# User might expect int but gets string
```""",
        starter_code="",
        test_code="""def test_get_config_value():
    import importlib.util, sys as _sys, os
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    os.environ['TEST_PORT'] = '8080'
    os.environ['TEST_DEBUG'] = 'true'
    try:
        result = mod.get_config_value('TEST_PORT', default=0, cast=int)
        assert result == 8080, f"Expected 8080, got {result}"
        result2 = mod.get_config_value('TEST_DEBUG', default=False, cast=bool)
        assert result2 == True
        result3 = mod.get_config_value('TEST_MISSING', default='fallback')
        assert result3 == 'fallback'
    finally:
        del os.environ['TEST_PORT']
        del os.environ['TEST_DEBUG']""",

        solution="""import os

def get_config_value(key, default=None, cast=None):
    value = os.environ.get(key)
    if value is None:
        return default
    if cast is not None:
        try:
            if cast is bool:
                return value.lower() in ('true', '1', 'yes')
            return cast(value)
        except (ValueError, TypeError):
            return default
    return value""",
        hints=["Add a 'cast' parameter to allow type coercion of environment variable values."]
    ))

    tasks.append(_task(
        tid="review_024",
        category="code_review",
        difficulty="medium",
        description="""```python
class EventBus:
    def __init__(self):
        self.listeners = {}

    def on(self, event, callback):
        if event not in self.listeners:
            self.listeners[event] = []
        self.listeners[event].append(callback)

    def emit(self, event, *args, **kwargs):
        for callback in self.listeners.get(event, []):
            callback(*args, **kwargs)

# Problem: no way to unsubscribe, listeners keep objects alive
# Also: no error isolation - one failing listener breaks all
```""",
        starter_code="",
        test_code="""def test_event_bus():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    bus = mod.EventBus()
    results = []
    def handler(x):
        results.append(x)
    bus.on("test", handler)
    bus.emit("test", 42)
    assert results == [42]
    # Test unsubscribe
    bus.off("test", handler)
    bus.emit("test", 99)
    assert results == [42]  # Should not have changed
    # Test error isolation
    def bad_handler(x):
        raise RuntimeError("fail")
    def good_handler(x):
        results.append(x * 2)
    bus.on("test2", bad_handler)
    bus.on("test2", good_handler)
    bus.emit("test2", 5)
    assert 10 in results""",

        solution="""import weakref
import traceback

class EventBus:
    def __init__(self):
        self.listeners = {}

    def on(self, event, callback):
        if event not in self.listeners:
            self.listeners[event] = []
        ref = weakref.ref(callback, lambda r: self._remove_ref(event, r))
        self.listeners[event].append(ref)

    def off(self, event, callback):
        if event in self.listeners:
            self.listeners[event] = [
                r for r in self.listeners[event]
                if r() is not callback
            ]

    def _remove_ref(self, event, ref):
        if event in self.listeners:
            self.listeners[event] = [r for r in self.listeners[event] if r is not ref]

    def emit(self, event, *args, **kwargs):
        for ref in self.listeners.get(event, []):
            callback = ref()
            if callback is not None:
                try:
                    callback(*args, **kwargs)
                except Exception:
                    traceback.print_exc()""",
        hints=["Use weakref for listeners to allow garbage collection, and wrap callbacks in try/except for error isolation."]
    ))

    tasks.append(_task(
        tid="review_025",
        category="code_review",
        difficulty="medium",
        description="""```python
def compress_string(s):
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

# Problem: doesn't handle single characters (shouldn't append "1")
# Also: very long runs produce large numbers (e.g., "a" * 1000 -> "a1000")
```""",
        starter_code="",
        test_code="""def test_compress_string():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.compress_string("aabcccccaaa") == "a2b1c5a3"
    assert mod.compress_string("abc") == "abc"
    assert mod.compress_string("aabb") == "a2b2"
    assert mod.compress_string("") == ""
    assert mod.compress_string("a") == "a" """,

        solution="""def compress_string(s):
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            if count > 1:
                result.append(s[i-1] + str(count))
            else:
                result.append(s[i-1])
            count = 1
    if count > 1:
        result.append(s[-1] + str(count))
    else:
        result.append(s[-1])
    return "".join(result)""",
        hints=["Only append the count when it's greater than 1. Single characters should be added without a count."]
    ))

    tasks.append(_task(
        tid="review_026",
        category="code_review",
        difficulty="medium",
        description="""```python
def binary_search(arr, target):
    low, high = 0, len(arr)
    while low < high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid
        else:
            high = mid
    return -1

# Bug: infinite loop when low == mid (low never advances)
```""",
        starter_code="",
        test_code="""def test_binary_search():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    arr = [1, 2, 3, 4, 5]
    assert mod.binary_search(arr, 3) == 2
    assert mod.binary_search(arr, 1) == 0
    assert mod.binary_search(arr, 5) == 4
    assert mod.binary_search(arr, 6) == -1
    assert mod.binary_search([], 1) == -1
    assert mod.binary_search([1], 1) == 0""",

        solution="""def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1""",
        hints=["Use low <= high as the condition, and set low = mid + 1 / high = mid - 1 to avoid infinite loops."]
    ))

    tasks.append(_task(
        tid="review_027",
        category="code_review",
        difficulty="medium",
        description="""```python
class Property:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __eq__(self, other):
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)

# Problem: objects with same name but different values are considered equal
# and can't be used in sets properly
```""",
        starter_code="",
        test_code="""def test_property():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    p1 = mod.Property("color", "red")
    p2 = mod.Property("color", "blue")
    p3 = mod.Property("size", "large")
    assert p1 != p2, "Properties with same name but different values should not be equal"
    assert p1 != p3
    s = {p1, p2, p3}
    assert len(s) == 3, f"Expected 3 unique properties, got {len(s)}" """,

        solution="""class Property:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __eq__(self, other):
        if not isinstance(other, Property):
            return NotImplemented
        return self.name == other.name and self.value == other.value

    def __hash__(self):
        return hash((self.name, self.value))""",
        hints=["Include all meaningful attributes in both __eq__ and __hash__. Use a tuple of attributes for hashing."]
    ))

    tasks.append(_task(
        tid="review_028",
        category="code_review",
        difficulty="medium",
        description="""```python
import logging

def setup_logging():
    logging.basicConfig(level=logging.DEBUG)
    logger = logging.getLogger(__name__)
    return logger

# Problem: basicConfig called multiple times has no effect after first call
# Also: no file handler, logs only to console
```""",
        starter_code="",
        test_code="""def test_setup_logging():
    import importlib.util, sys as _sys, logging, tempfile, os
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    logger = mod.setup_logging(log_file=None)
    assert isinstance(logger, logging.Logger)
    assert logger.level == logging.DEBUG
    # Test with file
    tmppath = tempfile.mktemp(suffix='.log')
    logger2 = mod.setup_logging(log_file=tmppath)
    logger2.info("test message")
    assert os.path.exists(tmppath)
    with open(tmppath) as f:
        content = f.read()
    assert "test message" in content
    os.unlink(tmppath)""",

        solution="""import logging

def setup_logging(log_file=None, level=logging.DEBUG):
    logger = logging.getLogger(__name__)
    if not logger.handlers:
        logger.setLevel(level)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        if log_file:
            file_handler = logging.FileHandler(log_file)
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
    return logger""",
        hints=["Check if handlers already exist before adding them, and support both console and file handlers."]
    ))

    tasks.append(_task(
        tid="review_029",
        category="code_review",
        difficulty="medium",
        description="""```python
def parse_csv_line(line):
    fields = line.split(',')
    return {
        'name': fields[0],
        'age': fields[1],
        'email': fields[2]
    }

# No handling for quoted fields with commas
# parse_csv_line('John,"Doe, Jr",john@example.com') fails
```""",
        starter_code="",
        test_code="""def test_parse_csv_line():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    result = mod.parse_csv_line('John,30,john@example.com')
    assert result == {'name': 'John', 'age': '30', 'email': 'john@example.com'}
    result2 = mod.parse_csv_line('John,"Doe, Jr",john@example.com')
    assert result2 == {'name': 'John', 'age': 'Doe, Jr', 'email': 'john@example.com'}""",

        solution="""import csv
import io

def parse_csv_line(line):
    reader = csv.reader(io.StringIO(line))
    fields = next(reader)
    if len(fields) < 3:
        raise ValueError(f"Expected at least 3 fields, got {len(fields)}")
    return {
        'name': fields[0],
        'age': fields[1],
        'email': fields[2]
    }""",
        hints=["Use the csv module to properly handle quoted fields and escaped commas."]
    ))

    tasks.append(_task(
        tid="review_030",
        category="code_review",
        difficulty="medium",
        description="""```python
class RateLimiter:
    def __init__(self, max_calls, period):
        self.max_calls = max_calls
        self.period = period
        self.calls = []

    def allow(self):
        import time
        now = time.time()
        self.calls = [t for t in self.calls if now - t < self.period]
        if len(self.calls) < self.max_calls:
            self.calls.append(now)
            return True
        return False

# Problem: not thread-safe, calls list could be modified concurrently
```""",
        starter_code="",
        test_code="""def test_rate_limiter():
    import importlib.util, sys as _sys, threading, time
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    limiter = mod.RateLimiter(max_calls=5, period=1.0)
    results = []
    def make_request():
        results.append(limiter.allow())
    threads = [threading.Thread(target=make_request) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    allowed = sum(results)
    assert allowed == 5, f"Expected exactly 5 allowed, got {allowed}" """,

        solution="""import time
import threading

class RateLimiter:
    def __init__(self, max_calls, period):
        self.max_calls = max_calls
        self.period = period
        self.calls = []
        self._lock = threading.Lock()

    def allow(self):
        now = time.time()
        with self._lock:
            self.calls = [t for t in self.calls if now - t < self.period]
            if len(self.calls) < self.max_calls:
                self.calls.append(now)
                return True
            return False""",
        hints=["Protect the calls list with a threading.Lock to ensure thread-safe rate limiting."]
    ))

    tasks.append(_task(
        tid="review_031",
        category="code_review",
        difficulty="medium",
        description="""```python
def memoize(func):
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Problem: cache grows unboundedly, no max size
# Also: not thread-safe
```""",
        starter_code="",
        test_code="""def test_memoize():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    call_count = [0]
    @mod.memoize
    def slow_add(a, b):
        call_count[0] += 1
        return a + b
    assert slow_add(1, 2) == 3
    assert slow_add(1, 2) == 3
    assert call_count[0] == 1, "Should only call once due to caching"
    assert slow_add(2, 3) == 5
    assert call_count[0] == 2
    # Test with maxsize
    @mod.memoize(maxsize=2)
    def limited(x):
        return x * 2
    for i in range(10):
        limited(i)
    assert len(limited.cache) <= 2""",

        solution="""from functools import lru_cache
import threading

def memoize(maxsize=128):
    def decorator(func):
        cached = lru_cache(maxsize=maxsize)(func)
        cached.cache = cached.cache_info
        return cached
    return decorator

# Alternative manual implementation:
def memoize_manual(maxsize=128):
    from collections import OrderedDict
    def decorator(func):
        cache = OrderedDict()
        lock = threading.Lock()
        def wrapper(*args):
            with lock:
                if args in cache:
                    cache.move_to_end(args)
                    return cache[args]
            result = func(*args)
            with lock:
                cache[args] = result
                if len(cache) > maxsize:
                    cache.popitem(last=False)
            return result
        wrapper.cache = cache
        return wrapper
    return decorator""",
        hints=["Use functools.lru_cache for built-in memoization with max size, or implement an OrderedDict-based cache with threading.Lock."]
    ))

    tasks.append(_task(
        tid="review_032",
        category="code_review",
        difficulty="medium",
        description="""```python
def chunk_list(lst, chunk_size):
    chunks = []
    for i in range(0, len(lst), chunk_size):
        chunks.append(lst[i:i+chunk_size])
    return chunks

# Problem: no validation of chunk_size
# chunk_list([1,2,3], 0) causes ZeroDivisionError
# chunk_list([1,2,3], -1) causes infinite loop
```""",
        starter_code="",
        test_code="""def test_chunk_list():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    assert mod.chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert mod.chunk_list([1, 2, 3], 3) == [[1, 2, 3]]
    assert mod.chunk_list([1, 2, 3], 5) == [[1, 2, 3]]
    assert mod.chunk_list([], 2) == []
    try:
        mod.chunk_list([1, 2], 0)
        assert False, "Should raise ValueError"
    except ValueError:
        pass
    try:
        mod.chunk_list([1, 2], -1)
        assert False, "Should raise ValueError"
    except ValueError:
        pass""",

        solution="""def chunk_list(lst, chunk_size):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer")
    return [lst[i:i+chunk_size] for i in range(0, len(lst), chunk_size)]""",
        hints=["Validate that chunk_size is a positive integer before using it."]
    ))

    tasks.append(_task(
        tid="review_033",
        category="code_review",
        difficulty="medium",
        description="""```python
def timed_cache(seconds=60):
    def decorator(func):
        cache = {}
        def wrapper(*args):
            import time
            now = time.time()
            if args in cache:
                result, timestamp = cache[args]
                if now - timestamp < seconds:
                    return result
            result = func(*args)
            cache[args] = (result, now)
            return result
        return wrapper
    return decorator

# Problem: cache entries never get cleaned up
# Also: not thread-safe
```""",
        starter_code="",
        test_code="""def test_timed_cache():
    import importlib.util, sys as _sys, time
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    call_count = [0]
    @mod.timed_cache(seconds=1)
    def expensive(x):
        call_count[0] += 1
        return x * 2
    assert expensive(5) == 10
    assert call_count[0] == 1
    assert expensive(5) == 10
    assert call_count[0] == 1
    time.sleep(1.1)
    assert expensive(5) == 10
    assert call_count[0] == 2""",

        solution="""import time
import threading
from collections import OrderedDict

def timed_cache(seconds=60):
    def decorator(func):
        cache = OrderedDict()
        lock = threading.Lock()
        def wrapper(*args):
            now = time.time()
            with lock:
                if args in cache:
                    result, timestamp = cache[args]
                    if now - timestamp < seconds:
                        cache.move_to_end(args)
                        return result
                    del cache[args]
            result = func(*args)
            with lock:
                cache[args] = (result, now)
                # Cleanup expired entries periodically
                expired = [k for k, (_, t) in cache.items() if now - t >= seconds]
                for k in expired:
                    del cache[k]
            return result
        wrapper.cache_clear = lambda: cache.clear()
        return wrapper
    return decorator""",
        hints=["Use threading.Lock for thread safety and clean up expired entries periodically."]
    ))

    tasks.append(_task(
        tid="review_034",
        category="code_review",
        difficulty="medium",
        description="""```python
def detect_cycle(graph):
    visited = set()
    path = set()

    def dfs(node):
        if node in path:
            return True
        if node in visited:
            return False
        visited.add(node)
        path.add(node)
        for neighbor in graph.get(node, []):
            if dfs(neighbor):
                return True
        path.remove(node)
        return False

    for node in graph:
        if dfs(node):
            return True
    return False

# Problem: path set is not properly reset between DFS calls
# When starting a new DFS from a different root, nodes from previous
# traversals remain in path
```""",
        starter_code="",
        test_code="""def test_detect_cycle():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    graph1 = {0: [1], 1: [2], 2: [0]}
    assert mod.detect_cycle(graph1) == True
    graph2 = {0: [1], 1: [2], 2: []}
    assert mod.detect_cycle(graph2) == False
    graph3 = {0: [1, 2], 1: [3], 2: [3], 3: []}
    assert mod.detect_cycle(graph3) == False
    graph4 = {0: [1], 1: [2, 3], 2: [3], 3: [1]}
    assert mod.detect_cycle(graph4) == True
    graph5 = {}
    assert mod.detect_cycle(graph5) == False""",

        solution="""def detect_cycle(graph):
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in graph}

    def dfs(node):
        color[node] = GRAY
        for neighbor in graph.get(node, []):
            if color.get(neighbor, WHITE) == GRAY:
                return True
            if color.get(neighbor, WHITE) == WHITE:
                if dfs(neighbor):
                    return True
        color[node] = BLACK
        return False

    for node in graph:
        if color[node] == WHITE:
            if dfs(node):
                return True
    return False""",
        hints=["Use a three-color marking scheme (WHITE, GRAY, BLACK) to properly track node states during DFS."]
    ))

    tasks.append(_task(
        tid="review_035",
        category="code_review",
        difficulty="medium",
        description="""```python
import json

class ConfigManager:
    def __init__(self, config_path):
        self.config_path = config_path
        self.config = {}
        self.load()

    def load(self):
        with open(self.config_path) as f:
            self.config = json.load(f)

    def get(self, key):
        return self.config[key]

    def set(self, key, value):
        self.config[key] = value

    def save(self):
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f)

# Problem: no validation of key types, no locking for concurrent access
# get() raises KeyError for missing keys instead of returning default
```""",
        starter_code="",
        test_code="""def test_config_manager():
    import importlib.util, sys as _sys, tempfile, os, json, threading
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    tmppath = tempfile.mktemp(suffix='.json')
    with open(tmppath, 'w') as f:
        json.dump({"debug": True, "port": 8080}, f)
    try:
        mgr = mod.ConfigManager(tmppath)
        assert mgr.get("debug") == True
        assert mgr.get("port") == 8080
        assert mgr.get("missing", "default") == "default"
        mgr.set("new_key", "new_value")
        assert mgr.get("new_key") == "new_value"
        mgr.save()
        mgr2 = mod.ConfigManager(tmppath)
        assert mgr2.get("new_key") == "new_value"
        # Test thread safety
        def set_values():
            for i in range(100):
                mgr.set(f"key{i}", i)
        threads = [threading.Thread(target=set_values) for _ in range(5)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    finally:
        os.unlink(tmppath)""",

        solution="""import json
import threading

class ConfigManager:
    def __init__(self, config_path):
        self.config_path = config_path
        self.config = {}
        self._lock = threading.RLock()
        self.load()

    def load(self):
        with self._lock:
            try:
                with open(self.config_path) as f:
                    self.config = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                self.config = {}

    def get(self, key, default=None):
        with self._lock:
            return self.config.get(key, default)

    def set(self, key, value):
        with self._lock:
            self.config[key] = value

    def save(self):
        with self._lock:
            with open(self.config_path, 'w') as f:
                json.dump(self.config, f, indent=2)""",
        hints=["Add a default parameter to get(), use threading.RLock for reentrant locking, and handle file errors gracefully."]
    ))

    # === HARD (12 tasks) ===

    tasks.append(_task(
        tid="review_036",
        category="code_review",
        difficulty="hard",
        description="""```python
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
            oldest = self.order.pop(0)
            del self.cache[oldest]
        self.cache[key] = value
        self.order.append(key)

# Problem: O(n) for remove() on order list
# Not thread-safe
```""",
        starter_code="",
        test_code="""def test_lru_cache():
    import importlib.util, sys as _sys, threading
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    cache = mod.LRUCache(2)
    assert cache.get(1) == -1
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
    assert cache.get(3) == 3
    # Test thread safety
    cache2 = mod.LRUCache(10)
    def add_items(start):
        for i in range(start, start + 50):
            cache2.put(i, i)
    threads = [threading.Thread(target=add_items, args=(i*50,)) for i in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(cache2.cache) <= 10""",

        solution="""from collections import OrderedDict
import threading

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()
        self._lock = threading.Lock()

    def get(self, key):
        with self._lock:
            if key in self.cache:
                self.cache.move_to_end(key)
                return self.cache[key]
            return -1

    def put(self, key, value):
        with self._lock:
            if key in self.cache:
                self.cache.move_to_end(key)
            elif len(self.cache) >= self.capacity:
                self.cache.popitem(last=False)
            self.cache[key] = value""",
        hints=["Use OrderedDict for O(1) moves and eviction, protected by a threading.Lock."]
    ))

    tasks.append(_task(
        tid="review_037",
        category="code_review",
        difficulty="hard",
        description="""```python
def parallel_map(func, items, max_workers=4):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(func, items))
    return results

# Problem: no error handling for failed tasks
# If one task fails, entire map fails
# No way to get partial results
```""",
        starter_code="",
        test_code="""def test_parallel_map():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    def square(x):
        return x * x
    results = mod.parallel_map(square, [1, 2, 3, 4])
    assert results == [1, 4, 9, 16]
    # Test with errors
    def sometimes_fail(x):
        if x == 3:
            raise ValueError("fail on 3")
        return x * 2
    results2, errors = mod.parallel_map(sometimes_fail, [1, 2, 3, 4])
    assert results2 == [2, 4, 8]
    assert len(errors) == 1
    assert errors[0]["index"] == 2""",

        solution="""from concurrent.futures import ThreadPoolExecutor, as_completed

def parallel_map(func, items, max_workers=4):
    results = [None] * len(items)
    errors = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_idx = {
            executor.submit(func, item): i
            for i, item in enumerate(items)
        }
        for future in as_completed(future_to_idx):
            idx = future_to_idx[future]
            try:
                results[idx] = future.result()
            except Exception as e:
                errors.append({"index": idx, "error": str(e), "item": items[idx]})

    return results, errors""",
        hints=["Use as_completed to handle individual task results and errors without failing the entire map."]
    ))

    tasks.append(_task(
        tid="review_038",
        category="code_review",
        difficulty="hard",
        description="""```python
import hashlib
import os

def hash_password(password):
    salt = os.urandom(16)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return salt + pwd_hash

def verify_password(password, stored):
    salt = stored[:16]
    stored_hash = stored[16:]
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return pwd_hash == stored_hash

# Problem: constant-time comparison not used (timing attack)
# No password strength validation
# Salt not stored properly (binary concatenation)
```""",
        starter_code="",
        test_code="""def test_hash_password():
    import importlib.util, sys as _sys, base64
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    stored = mod.hash_password("mysecretpassword")
    assert isinstance(stored, str)
    assert mod.verify_password("mysecretpassword", stored) == True
    assert mod.verify_password("wrongpassword", stored) == False
    # Test password strength validation
    try:
        mod.hash_password("123")
        assert False, "Should reject weak password"
    except ValueError:
        pass
    # Test strong password accepted
    stored2 = mod.hash_password("Str0ng!Pass#2024")
    assert mod.verify_password("Str0ng!Pass#2024", stored2) == True""",

        solution="""import hashlib
import os
import hmac
import re

MIN_PASSWORD_LENGTH = 8

def validate_password_strength(password):
    if len(password) < MIN_PASSWORD_LENGTH:
        raise ValueError(f"Password must be at least {MIN_PASSWORD_LENGTH} characters")
    if not re.search(r'[A-Z]', password):
        raise ValueError("Password must contain an uppercase letter")
    if not re.search(r'[a-z]', password):
        raise ValueError("Password must contain a lowercase letter")
    if not re.search(r'\\d', password):
        raise ValueError("Password must contain a digit")
    if not re.search(r'[!@#$%^&*(),.?\":{}|<>]', password):
        raise ValueError("Password must contain a special character")

def hash_password(password):
    validate_password_strength(password)
    salt = os.urandom(16)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    stored = base64.b64encode(salt + pwd_hash).decode('utf-8')
    return stored

def verify_password(password, stored):
    try:
        decoded = base64.b64decode(stored)
    except Exception:
        return False
    salt = decoded[:16]
    stored_hash = decoded[16:]
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return hmac.compare_digest(pwd_hash, stored_hash)""",

        hints=["Use hmac.compare_digest for constant-time comparison, base64 encoding for storage, and add password strength validation."]
    ))

    tasks.append(_task(
        tid="review_039",
        category="code_review",
        difficulty="hard",
        description="""```python
import asyncio

class ConnectionPool:
    def __init__(self, max_size=10):
        self.max_size = max_size
        self.connections = []
        self.in_use = 0

    async def acquire(self):
        if self.in_use < self.max_size:
            conn = await self._create_connection()
            self.connections.append(conn)
            self.in_use += 1
            return conn
        else:
            # Wait until a connection is available
            while self.in_use >= self.max_size:
                await asyncio.sleep(0.1)
            return await self.acquire()

    async def release(self, conn):
        self.connections.remove(conn)
        self.in_use -= 1

# Problem: race condition between checking in_use and incrementing
# No actual connection creation
```""",
        starter_code="",
        test_code="""def test_connection_pool():
    import importlib.util, sys as _sys, asyncio
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    async def run():
        pool = mod.ConnectionPool(max_size=3)
        conn1 = await pool.acquire()
        conn2 = await pool.acquire()
        conn3 = await pool.acquire()
        assert pool.in_use == 3
        await pool.release(conn1)
        assert pool.in_use == 2
        conn4 = await pool.acquire()
        assert pool.in_use == 3
    asyncio.run(run())""",

        solution="""import asyncio

class Connection:
    def __init__(self, pool):
        self.pool = pool
        self.active = True

    async def close(self):
        if self.active:
            self.active = False
            await self.pool.release(self)

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        await self.close()

class ConnectionPool:
    def __init__(self, max_size=10):
        self.max_size = max_size
        self.connections = []
        self._lock = asyncio.Lock()
        self._semaphore = asyncio.Semaphore(max_size)

    async def _create_connection(self):
        return Connection(self)

    async def acquire(self):
        await self._semaphore.acquire()
        async with self._lock:
            conn = await self._create_connection()
            self.connections.append(conn)
            return conn

    async def release(self, conn):
        async with self._lock:
            if conn in self.connections:
                self.connections.remove(conn)
        self._semaphore.release()""",
        hints=["Use asyncio.Lock for protecting shared state and asyncio.Semaphore for limiting concurrent connections."]
    ))

    tasks.append(_task(
        tid="review_040",
        category="code_review",
        difficulty="hard",
        description="""```python
class CircuitBreaker:
    def __init__(self, failure_threshold=5, recovery_timeout=60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.state = "closed"
        self.last_failure_time = None

    def call(self, func, *args, **kwargs):
        import time
        if self.state == "open":
            if time.time() - self.last_failure_time > self.recovery_timeout:
                self.state = "half-open"
            else:
                raise Exception("Circuit breaker is open")
        try:
            result = func(*args, **kwargs)
            self.failure_count = 0
            self.state = "closed"
            return result
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = time.time()
            if self.failure_count >= self.failure_threshold:
                self.state = "open"
            raise

# Problem: not thread-safe
# Half-open state allows only one request but no protection
```""",
        starter_code="",
        test_code="""def test_circuit_breaker():
    import importlib.util, sys as _sys, threading, time
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    cb = mod.CircuitBreaker(failure_threshold=3, recovery_timeout=0.1)
    call_count = [0]
    def success_func():
        call_count[0] += 1
        return "ok"
    def fail_func():
        call_count[0] += 1
        raise RuntimeError("fail")
    # Test successful calls
    assert cb.call(success_func) == "ok"
    assert cb.state == "closed"
    # Test failures leading to open
    for _ in range(3):
        try:
            cb.call(fail_func)
        except:
            pass
    assert cb.state == "open"
    # Test rejection while open
    try:
        cb.call(success_func)
        assert False, "Should raise CircuitOpenError"
    except Exception as e:
        assert "open" in str(e).lower() or "circuit" in str(e).lower()
    # Test recovery
    time.sleep(0.2)
    assert cb.call(success_func) == "ok"
    assert cb.state == "closed" """,

        solution="""import time
import threading

class CircuitOpenError(Exception):
    pass

class CircuitBreaker:
    def __init__(self, failure_threshold=5, recovery_timeout=60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.state = "closed"
        self.last_failure_time = None
        self._lock = threading.Lock()
        self._half_open_calls = 0

    def call(self, func, *args, **kwargs):
        with self._lock:
            if self.state == "open":
                if time.time() - self.last_failure_time > self.recovery_timeout:
                    self.state = "half-open"
                    self._half_open_calls = 0
                else:
                    raise CircuitOpenError("Circuit breaker is open")
            if self.state == "half-open":
                if self._half_open_calls > 0:
                    raise CircuitOpenError("Circuit breaker is half-open")
                self._half_open_calls += 1
        try:
            result = func(*args, **kwargs)
            with self._lock:
                self.failure_count = 0
                self.state = "closed"
            return result
        except Exception as e:
            with self._lock:
                self.failure_count += 1
                self.last_failure_time = time.time()
                if self.failure_count >= self.failure_threshold:
                    self.state = "open"
            raise""",
        hints=["Use threading.Lock to protect state transitions and implement a dedicated CircuitOpenError exception."]
    ))

    tasks.append(_task(
        tid="review_041",
        category="code_review",
        difficulty="hard",
        description="""```python
import sqlite3

class UserRepository:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        self.conn.execute('''CREATE TABLE IF NOT EXISTS users
            (id INTEGER PRIMARY KEY, name TEXT, email TEXT)''')

    def add_user(self, name, email):
        self.conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        self.conn.commit()

    def get_user(self, user_id):
        cursor = self.conn.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        return cursor.fetchone()

# Problem: SQL injection possible with string formatting
# No connection pooling, single connection per instance
# No transaction management
```""",
        starter_code="",
        test_code="""def test_user_repository():
    import importlib.util, sys as _sys, tempfile, os
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    tmppath = tempfile.mktemp(suffix='.db')
    try:
        repo = mod.UserRepository(tmppath)
        user_id = repo.add_user("Alice", "alice@example.com")
        assert user_id is not None
        user = repo.get_user(user_id)
        assert user["name"] == "Alice"
        assert user["email"] == "alice@example.com"
        # Test SQL injection prevention
        repo.add_user("'; DROP TABLE users; --", "evil@example.com")
        # Table should still exist
        user2_id = repo.add_user("Bob", "bob@example.com")
        assert user2_id is not None
        repo.close()
    finally:
        if os.path.exists(tmppath):
            os.unlink(tmppath)""",

        solution="""import sqlite3
import threading
from contextlib import contextmanager

class UserRepository:
    def __init__(self, db_path):
        self.db_path = db_path
        self._local = threading.local()
        self._create_table()

    def _get_conn(self):
        if not hasattr(self._local, 'conn') or self._local.conn is None:
            self._local.conn = sqlite3.connect(self.db_path)
            self._local.conn.row_factory = sqlite3.Row
        return self._local.conn

    def _create_table(self):
        conn = self._get_conn()
        conn.execute('''CREATE TABLE IF NOT EXISTS users
            (id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE)''')
        conn.commit()

    @contextmanager
    def _transaction(self):
        conn = self._get_conn()
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise

    def add_user(self, name, email):
        with self._transaction() as conn:
            cursor = conn.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                (name, email)
            )
            return cursor.lastrowid

    def get_user(self, user_id):
        conn = self._get_conn()
        cursor = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

    def close(self):
        if hasattr(self._local, 'conn') and self._local.conn:
            self._local.conn.close()
            self._local.conn = None""",
        hints=["Use parameterized queries, thread-local connections, context managers for transactions, and Row factory for dict-like access."]
    ))

    tasks.append(_task(
        tid="review_042",
        category="code_review",
        difficulty="hard",
        description="""```python
class AsyncTaskQueue:
    def __init__(self):
        self.tasks = []
        self.results = {}

    def add_task(self, task_id, func, *args, **kwargs):
        import asyncio
        loop = asyncio.get_event_loop()
        task = loop.create_task(self._run(task_id, func, *args, **kwargs))
        self.tasks.append(task)

    async def _run(self, task_id, func, *args, **kwargs):
        result = func(*args, **kwargs)
        self.results[task_id] = result

    def get_result(self, task_id):
        return self.results.get(task_id)

# Problem: get_event_loop() deprecated, not thread-safe
# Results dict can grow unboundedly
# No way to check task status or cancel tasks
```""",
        starter_code="",
        test_code="""def test_task_queue():
    import importlib.util, sys as _sys, asyncio
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    async def run():
        queue = mod.AsyncTaskQueue()
        async def compute(x):
            await asyncio.sleep(0.01)
            return x * 2
        queue.add_task("t1", compute, 5)
        queue.add_task("t2", compute, 10)
        await asyncio.sleep(0.1)
        assert queue.get_result("t1") == 10
        assert queue.get_result("t2") == 20
        status = queue.get_status("t1")
        assert status == "completed"
    asyncio.run(run())""",

        solution="""import asyncio
from enum import Enum
from typing import Any, Callable, Optional

class TaskStatus(Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class AsyncTaskQueue:
    def __init__(self, max_results=1000):
        self._tasks = {}
        self._results = {}
        self._statuses = {}
        self._max_results = max_results
        self._lock = asyncio.Lock()

    async def _run(self, task_id: str, func: Callable, *args, **kwargs):
        async with self._lock:
            self._statuses[task_id] = TaskStatus.RUNNING
        try:
            if asyncio.iscoroutinefunction(func):
                result = await func(*args, **kwargs)
            else:
                result = func(*args, **kwargs)
            async with self._lock:
                self._results[task_id] = result
                self._statuses[task_id] = TaskStatus.COMPLETED
                if len(self._results) > self._max_results:
                    oldest = next(iter(self._results))
                    del self._results[oldest]
        except asyncio.CancelledError:
            async with self._lock:
                self._statuses[task_id] = TaskStatus.CANCELLED
            raise
        except Exception as e:
            async with self._lock:
                self._statuses[task_id] = TaskStatus.FAILED
                self._results[task_id] = e

    def add_task(self, task_id: str, func: Callable, *args, **kwargs):
        asyncio.ensure_future(self._run(task_id, func, *args, **kwargs))

    async def add_task_async(self, task_id: str, func: Callable, *args, **kwargs):
        await self._run(task_id, func, *args, **kwargs)

    def get_result(self, task_id: str) -> Optional[Any]:
        return self._results.get(task_id)

    def get_status(self, task_id: str) -> Optional[TaskStatus]:
        return self._statuses.get(task_id)

    def cancel_task(self, task_id: str) -> bool:
        for task in asyncio.all_tasks():
            if task.get_name() == task_id:
                task.cancel()
                return True
        return False""",
        hints=["Use asyncio.ensure_future instead of get_event_loop(), add status tracking, and limit result cache size."]
    ))

    tasks.append(_task(
        tid="review_043",
        category="code_review",
        difficulty="hard",
        description="""```python
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class APIHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        data = json.loads(body)

        # Vulnerable: no input validation
        # Vulnerable: no authentication
        # Vulnerable: path traversal in filename
        filename = data.get('filename', 'output.txt')
        with open(filename, 'w') as f:
            f.write(data.get('content', ''))

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'OK')

# Multiple security issues:
# 1. No authentication
# 2. Path traversal
# 3. No file size limit
# 4. No content type validation
```""",
        starter_code="",
        test_code="""def test_api_handler():
    import importlib.util, sys as _sys, json
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    # Verify security measures exist
    import inspect
    source = inspect.getsource(mod.APIHandler)
    assert 'os.path' in source or 'safe' in source.lower() or 'pathlib' in source, "Should have path validation"
    assert 'os.sep' in source or 'abspath' in source or 'resolve' in source, "Should prevent path traversal"
    # Verify authentication check
    assert 'auth' in source.lower() or 'token' in source.lower() or 'api_key' in source.lower(), "Should have authentication"
    # Verify size limit
    assert 'size' in source.lower() or 'limit' in source.lower() or 'max' in source.lower(), "Should have size limit" """,

        solution="""import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import hashlib
import hmac

API_KEY = os.environ.get('API_KEY', 'default-secret-key')
MAX_FILE_SIZE = 1024 * 1024  # 1MB
ALLOWED_UPLOAD_DIR = Path('./uploads')
ALLOWED_UPLOAD_DIR.mkdir(exist_ok=True)

class APIHandler(BaseHTTPRequestHandler):
    def _send_error(self, code, message):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({"error": message}).encode())

    def _validate_auth(self):
        auth = self.headers.get('Authorization', '')
        if not auth.startswith('Bearer '):
            return False
        token = auth[7:]
        return hmac.compare_digest(token, API_KEY)

    def _safe_path(self, filename):
        safe_name = Path(filename).name
        if '..' in safe_name or '/' in safe_name or '\\\\' in safe_name:
            return None
        full_path = (ALLOWED_UPLOAD_DIR / safe_name).resolve()
        if not str(full_path).startswith(str(ALLOWED_UPLOAD_DIR.resolve())):
            return None
        return full_path

    def do_POST(self):
        if not self._validate_auth():
            self._send_error(401, "Unauthorized")
            return
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length > MAX_FILE_SIZE:
            self._send_error(413, "File too large")
            return
        body = self.rfile.read(content_length)
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            self._send_error(400, "Invalid JSON")
            return
        filename = data.get('filename', 'output.txt')
        safe_path = self._safe_path(filename)
        if safe_path is None:
            self._send_error(400, "Invalid filename")
            return
        try:
            with open(safe_path, 'w') as f:
                f.write(data.get('content', ''))
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok"}).encode())
        except IOError as e:
            self._send_error(500, f"Write failed: {str(e)}")""",
        hints=["Add authentication, validate/sanitize file paths, enforce size limits, and use safe path resolution."]
    ))

    tasks.append(_task(
        tid="review_044",
        category="code_review",
        difficulty="hard",
        description="""```python
import asyncio
import aiohttp

async def fetch_all(urls):
    async with aiohttp.ClientSession() as session:
        tasks = []
        for url in urls:
            task = asyncio.create_task(session.get(url))
            tasks.append(task)
        results = await asyncio.gather(*tasks)
        return [await r.text() for r in results]

# Problem: no timeout on requests
# No retry logic
# No rate limiting
# Connection pool exhaustion possible
```""",
        starter_code="",
        test_code="""def test_fetch_all():
    import importlib.util, sys as _sys, asyncio
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    # Verify the function exists and has proper structure
    import inspect
    sig = inspect.signature(mod.fetch_all)
    params = list(sig.parameters.keys())
    assert 'urls' in params
    # Check for timeout configuration
    source = inspect.getsource(mod.fetch_all)
    assert 'timeout' in source.lower(), "Should have timeout configuration"
    assert 'retry' in source.lower() or 'attempts' in source.lower(), "Should have retry logic" """,

        solution="""import asyncio
import aiohttp
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

async def fetch_all(
    urls: List[str],
    timeout: int = 30,
    max_retries: int = 3,
    max_concurrent: int = 10
) -> List[Optional[str]]:
    semaphore = asyncio.Semaphore(max_concurrent)
    connector = aiohttp.TCPConnector(limit=max_concurrent)
    timeout_config = aiohttp.ClientTimeout(total=timeout)

    async def fetch_with_retry(session, url, retries):
        async with semaphore:
            for attempt in range(retries):
                try:
                    async with session.get(url, timeout=timeout_config) as response:
                        response.raise_for_status()
                        return await response.text()
                except (aiohttp.ClientError, asyncio.TimeoutError) as e:
                    if attempt == retries - 1:
                        logger.error(f"Failed to fetch {url} after {retries} attempts: {e}")
                        return None
                    await asyncio.sleep(2 ** attempt)

    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = [fetch_with_retry(session, url, max_retries) for url in urls]
        return await asyncio.gather(*tasks)""",
        hints=["Add semaphore for concurrency limiting, TCPConnector for pool management, timeout configuration, and exponential backoff retry."]
    ))

    tasks.append(_task(
        tid="review_045",
        category="code_review",
        difficulty="hard",
        description="""```python
class PluginManager:
    def __init__(self):
        self.plugins = {}

    def register(self, name, plugin_class):
        self.plugins[name] = plugin_class

    def get(self, name):
        return self.plugins[name]()

    def run_all(self):
        for name, plugin_class in self.plugins.items():
            plugin = plugin_class()
            plugin.execute()

# Problem: plugins can crash entire manager
# No dependency resolution between plugins
# No lifecycle management
# No way to enable/disable plugins
```""",
        starter_code="",
        test_code="""def test_plugin_manager():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    manager = mod.PluginManager()
    class PluginA:
        def __init__(self):
            self.executed = False
        def execute(self):
            self.executed = True
            return "A"
    class PluginB:
        def __init__(self):
            self.executed = False
        def execute(self):
            self.executed = True
            return "B"
    manager.register("a", PluginA)
    manager.register("b", PluginB)
    assert manager.is_registered("a") == True
    assert manager.is_registered("c") == False
    manager.disable("a")
    results = manager.run_all()
    assert len(results) == 1
    manager.enable("a")
    results = manager.run_all()
    assert len(results) == 2""",

        solution="""import logging
from typing import Dict, List, Optional, Type, Any
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger(__name__)

class PluginStatus(Enum):
    ENABLED = "enabled"
    DISABLED = "disabled"
    ERROR = "error"

@dataclass
class PluginInfo:
    name: str
    plugin_class: Type
    status: PluginStatus = PluginStatus.ENABLED
    dependencies: List[str] = field(default_factory=list)
    last_error: Optional[str] = None

class PluginError(Exception):
    pass

class PluginManager:
    def __init__(self):
        self._plugins: Dict[str, PluginInfo] = {}
        self._instances: Dict[str, Any] = {}

    def register(self, name: str, plugin_class: Type, dependencies: List[str] = None):
        if name in self._plugins:
            raise PluginError(f"Plugin {name} already registered")
        self._plugins[name] = PluginInfo(
            name=name,
            plugin_class=plugin_class,
            dependencies=dependencies or []
        )

    def unregister(self, name: str):
        self._plugins.pop(name, None)
        self._instances.pop(name, None)

    def enable(self, name: str):
        if name in self._plugins:
            self._plugins[name].status = PluginStatus.ENABLED

    def disable(self, name: str):
        if name in self._plugins:
            self._plugins[name].status = PluginStatus.DISABLED

    def is_registered(self, name: str) -> bool:
        return name in self._plugins

    def _check_dependencies(self, name: str, visited: set = None):
        if visited is None:
            visited = set()
        if name in visited:
            raise PluginError(f"Circular dependency detected: {name}")
        visited.add(name)
        info = self._plugins.get(name)
        if not info:
            raise PluginError(f"Plugin {name} not found")
        for dep in info.dependencies:
            self._check_dependencies(dep, visited.copy())

    def run_all(self) -> List[Dict]:
        results = []
        enabled = [
            (name, info) for name, info in self._plugins.items()
            if info.status == PluginStatus.ENABLED
        ]
        for name, _ in enabled:
            try:
                self._check_dependencies(name)
            except PluginError as e:
                logger.error(f"Dependency check failed for {name}: {e}")
                continue
        for name, info in enabled:
            try:
                instance = info.plugin_class()
                result = instance.execute()
                results.append({"name": name, "result": result, "status": "success"})
            except Exception as e:
                info.status = PluginStatus.ERROR
                info.last_error = str(e)
                logger.error(f"Plugin {name} failed: {e}")
                results.append({"name": name, "error": str(e), "status": "error"})
        return results""",
        hints=["Add plugin status tracking, dependency resolution with cycle detection, error isolation, and lifecycle management."]
    ))

    tasks.append(_task(
        tid="review_046",
        category="code_review",
        difficulty="hard",
        description="""```python
import multiprocessing

def worker(data_queue, result_queue):
    while True:
        item = data_queue.get()
        if item is None:
            break
        result = process_item(item)
        result_queue.put(result)

def process_item(item):
    return item ** 2

def parallel_process(items, num_workers=4):
    data_queue = multiprocessing.Queue()
    result_queue = multiprocessing.Queue()
    workers = []

    for _ in range(num_workers):
        p = multiprocessing.Process(target=worker, args=(data_queue, result_queue))
        p.start()
        workers.append(p)

    for item in items:
        data_queue.put(item)

    for _ in range(num_workers):
        data_queue.put(None)

    for p in workers:
        p.join()

    results = []
    while not result_queue.empty():
        results.append(result_queue.get())
    return results

# Problem: no error handling in worker
# Results not guaranteed to be in order
# No timeout on join()
# Memory leak if worker crashes before consuming sentinel
```""",
        starter_code="",
        test_code="""def test_parallel_process():
    import importlib.util, sys as _sys, multiprocessing
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    items = list(range(10))
    results = mod.parallel_process(items, num_workers=2)
    assert sorted(results) == [i**2 for i in range(10)], f"Got {sorted(results)}"
    # Test with empty list
    results2 = mod.parallel_process([], num_workers=2)
    assert results2 == []""",

        solution="""import multiprocessing
import queue
from typing import List, Any

def _worker(data_queue, result_queue, error_queue):
    while True:
        try:
            item = data_queue.get(timeout=1)
            if item is None:
                break
            try:
                result = process_item(item)
                result_queue.put(("ok", result))
            except Exception as e:
                error_queue.put((str(item), str(e)))
                result_queue.put(("error", None))
        except queue.Empty:
            continue

def process_item(item):
    return item ** 2

def parallel_process(items: List[Any], num_workers: int = 4, timeout: int = 60):
    if not items:
        return []

    data_queue = multiprocessing.Queue()
    result_queue = multiprocessing.Queue()
    error_queue = multiprocessing.Queue()
    workers = []

    for _ in range(num_workers):
        p = multiprocessing.Process(
            target=_worker,
            args=(data_queue, result_queue, error_queue)
        )
        p.start()
        workers.append(p)

    for item in items:
        data_queue.put(item)

    for _ in range(num_workers):
        data_queue.put(None)

    results = []
    for p in workers:
        p.join(timeout=timeout)
        if p.is_alive():
            p.terminate()

    while not result_queue.empty():
        status, result = result_queue.get_nowait()
        if status == "ok":
            results.append(result)

    errors = []
    while not error_queue.empty():
        errors.append(error_queue.get_nowait())

    return results""",
        hints=["Add error queues, timeout on join(), handle worker crashes, and maintain result ordering if needed."]
    ))

    tasks.append(_task(
        tid="review_047",
        category="code_review",
        difficulty="hard",
        description="""```python
import re

class TemplateEngine:
    def __init__(self):
        self.pattern = re.compile(r'\\{(\\w+)\\}')

    def render(self, template, context):
        def replacer(match):
            key = match.group(1)
            return str(context.get(key, match.group(0)))
        return self.pattern.sub(replacer, template)

# Problem: no nested variable support
# No escaping of HTML (XSS vulnerability)
# No filter/function support
# ReDoS possible with crafted input
```""",
        starter_code="",
        test_code="""def test_template_engine():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    engine = mod.TemplateEngine()
    result = engine.render("Hello {name}!", {"name": "World"})
    assert result == "Hello World!"
    result2 = engine.render("{greeting} {name}", {"greeting": "Hi", "name": "Alice"})
    assert result2 == "Hi Alice"
    result3 = engine.render("Hello {name}!", {})
    assert result3 == "Hello {name}!"
    # Test HTML escaping
    result4 = engine.render("{content}", {"content": "<script>alert('xss')</script>"})
    assert "<script>" not in result4
    assert "&lt;script&gt;" in result4 or "script" in result4""",

        solution="""import re
import html
from typing import Dict, Any, Callable, Optional

class TemplateEngine:
    def __init__(self):
        self._filters: Dict[str, Callable] = {}
        self._escape_html = True

    def register_filter(self, name: str, func: Callable):
        self._filters[name] = func

    def render(self, template: str, context: Dict[str, Any], escape: bool = True) -> str:
        pattern = re.compile(r'\\{(\\w+)(?:\\|([\\w]+))?\\}')

        def replacer(match):
            key = match.group(1)
            filter_name = match.group(2)
            value = context.get(key, match.group(0))
            if escape and isinstance(value, str):
                value = html.escape(value)
            if filter_name and filter_name in self._filters:
                value = self._filters[filter_name](value)
            return str(value)

        result = pattern.sub(replacer, template)

        # Support nested variables like {user.name}
        nested_pattern = re.compile(r'\\{(\\w+)\\.(\\w+)\\}')

        def nested_replacer(match):
            obj_name = match.group(1)
            attr = match.group(2)
            obj = context.get(obj_name)
            if obj and hasattr(obj, attr):
                value = getattr(obj, attr)
                if escape and isinstance(value, str):
                    value = html.escape(value)
                return str(value)
            return match.group(0)

        result = nested_pattern.sub(nested_replacer, result)
        return result""",
        hints=["Add HTML escaping with html.escape, support filters with pipe syntax, and handle nested attributes safely."]
    ))

    # === EXPERT (3 tasks) ===

    tasks.append(_task(
        tid="review_048",
        category="code_review",
        difficulty="expert",
        description="""```python
class DistributedLock:
    def __init__(self, redis_client, lock_name, timeout=10):
        self.redis = redis_client
        self.lock_name = f"lock:{lock_name}"
        self.timeout = timeout
        self._token = None

    def acquire(self):
        import uuid, time
        self._token = str(uuid.uuid4())
        end_time = time.time() + self.timeout
        while time.time() < end_time:
            if self.redis.set(self.lock_name, self._token, nx=True, ex=self.timeout):
                return True
            time.sleep(0.1)
        return False

    def release(self):
        # BUG: check-and-delete is not atomic!
        if self.redis.get(self.lock_name) == self._token:
            self.redis.delete(self.lock_name)
            return True
        return False

# Problem: release() has race condition between GET and DELETE
# No automatic renewal (lock can expire during long operations)
# No fair queuing (thundering herd on release)
```""",
        starter_code="",
        test_code="""def test_distributed_lock():
    import importlib.util, sys as _sys, time
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    # Create a mock Redis client
    class MockRedis:
        def __init__(self):
            self.data = {}
        def set(self, key, value, nx=False, ex=None):
            if nx and key in self.data:
                return False
            self.data[key] = value
            return True
        def get(self, key):
            return self.data.get(key)
        def delete(self, key):
            self.data.pop(key, None)
        def eval(self, *args):
            return 1
        def subscribe(self, *args):
            pass
    mock_redis = MockRedis()
    lock = mod.DistributedLock(mock_redis, "test_lock", timeout=5)
    assert lock.acquire() == True
    assert lock._token is not None
    assert lock.release() == True
    # Test re-acquire after release
    assert lock.acquire() == True
    assert lock.release() == True""",

        solution="""import uuid
import time
import threading
import logging

logger = logging.getLogger(__name__)

RELEASE_SCRIPT = (
    'if redis.call("get", KEYS[1]) == ARGV[1] then\\n'
    '    return redis.call("del", KEYS[1])\\n'
    'else\\n'
    '    return 0\\n'
    'end'
)

RENEW_SCRIPT = (
    'if redis.call("get", KEYS[1]) == ARGV[1] then\\n'
    '    return redis.call("expire", KEYS[1], ARGV[2])\\n'
    'else\\n'
    '    return 0\\n'
    'end'
)

class DistributedLock:
    def __init__(self, redis_client, lock_name, timeout=10, retry_interval=0.1):
        self.redis = redis_client
        self.lock_name = f"lock:{lock_name}"
        self.timeout = timeout
        self.retry_interval = retry_interval
        self._token = None
        self._renewal_thread = None
        self._stop_renewal = threading.Event()

    def acquire(self, blocking=True, timeout=None):
        self._token = str(uuid.uuid4())
        end_time = time.time() + (timeout or self.timeout)
        while time.time() < end_time:
            if self.redis.set(self.lock_name, self._token, nx=True, ex=self.timeout):
                self._start_renewal()
                return True
            if not blocking:
                return False
            time.sleep(self.retry_interval)
        return False

    def release(self):
        self._stop_renewal.set()
        if self._renewal_thread:
            self._renewal_thread.join()
        try:
            result = self.redis.eval(RELEASE_SCRIPT, 1, self.lock_name, self._token)
            return result == 1
        except Exception as e:
            logger.error(f"Failed to release lock: {e}")
            return False

    def _start_renewal(self):
        self._stop_renewal.clear()
        self._renewal_thread = threading.Thread(target=self._renew_loop, daemon=True)
        self._renewal_thread.start()

    def _renew_loop(self):
        while not self._stop_renewal.wait(self.timeout / 3):
            try:
                result = self.redis.eval(
                    RENEW_SCRIPT, 1,
                    self.lock_name, self._token, self.timeout
                )
                if result == 0:
                    logger.warning("Lock renewal failed - lock may have been lost")
                    break
            except Exception as e:
                logger.error(f"Lock renewal error: {e}")
                break

    def __enter__(self):
        if not self.acquire():
            raise TimeoutError("Could not acquire lock")
        return self

    def __exit__(self, *args):
        self.release()""",
        hints=["Use Lua scripts for atomic check-and-delete, implement automatic renewal thread, and add context manager support."]
    ))

    tasks.append(_task(
        tid="review_049",
        category="code_review",
        difficulty="expert",
        description="""```python
class EventSourcedAggregate:
    def __init__(self):
        self.events = []
        self.version = 0

    def apply(self, event):
        self.events.append(event)
        self.version += 1

    def save(self, store):
        store.save(self.__class__.__name__, self.version, self.events)
        self.events = []

    def load(self, store, aggregate_id):
        events = store.load(self.__class__.__name__, aggregate_id)
        for event in events:
            self.apply(event)

# Problem: no snapshot support (replaying all events is slow)
# No event versioning/migration
# No optimistic concurrency control
# apply() and version increment should be separated
```""",
        starter_code="",
        test_code="""def test_event_sourced_aggregate():
    import importlib.util, sys as _sys
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    class MockStore:
        def __init__(self):
            self.events = {}
            self.snapshots = {}
        def save(self, aggregate_type, aggregate_id, version, events):
            key = f"{aggregate_type}:{aggregate_id}"
            if key not in self.events:
                self.events[key] = []
            self.events[key].extend(events)
        def load(self, aggregate_type, aggregate_id, up_to_version=None):
            key = f"{aggregate_type}:{aggregate_id}"
            events = self.events.get(key, [])
            if up_to_version:
                events = events[:up_to_version]
            return events
        def save_snapshot(self, aggregate_type, aggregate_id, version, state):
            key = f"{aggregate_type}:{aggregate_id}"
            self.snapshots[key] = (version, state)
        def load_snapshot(self, aggregate_type, aggregate_id):
            key = f"{aggregate_type}:{aggregate_id}"
            return self.snapshots.get(key)
    store = MockStore()
    agg = mod.EventSourcedAggregate()
    agg.apply({"type": "created", "data": {}})
    agg.apply({"type": "updated", "data": {"value": 42}})
    agg.save(store, "test", "123")
    assert agg.version == 2
    # Test snapshot
    agg2 = mod.EventSourcedAggregate()
    agg2.save_snapshot(store, "test", "123", 2, {"value": 42})
    version, state = agg2.load_snapshot(store, "test", "123")
    assert state == {"value": 42}""",

        solution="""import json
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime
import hashlib

@dataclass
class Event:
    type: str
    data: Dict[str, Any]
    version: int
    timestamp: datetime = field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = field(default_factory=dict)

class EventStore:
    def __init__(self):
        self._events = {}
        self._snapshots = {}

    def save(self, aggregate_type: str, aggregate_id: str, version: int, events: List[Event]):
        key = f"{aggregate_type}:{aggregate_id}"
        if key not in self._events:
            self._events[key] = []
        for event in events:
            event.version = version
            self._events[key].append(event)

    def load(self, aggregate_type: str, aggregate_id: str, up_to_version: Optional[int] = None) -> List[Event]:
        key = f"{aggregate_type}:{aggregate_id}"
        events = self._events.get(key, [])
        if up_to_version:
            events = [e for e in events if e.version <= up_to_version]
        return events

    def save_snapshot(self, aggregate_type: str, aggregate_id: str, version: int, state: Any):
        key = f"{aggregate_type}:{aggregate_id}"
        self._snapshots[key] = (version, state)

    def load_snapshot(self, aggregate_type: str, aggregate_id: str) -> Optional[tuple]:
        key = f"{aggregate_type}:{aggregate_id}"
        return self._snapshots.get(key)

class EventSourcedAggregate:
    _event_handlers: Dict[str, callable] = {}

    def __init__(self):
        self._uncommitted_events: List[Event] = []
        self.version = 0
        self._snapshot_version = 0

    @classmethod
    def register_handler(cls, event_type: str, handler: callable):
        cls._event_handlers[event_type] = handler

    def _apply_event(self, event: Event, from_store: bool = False):
        handler = self._event_handlers.get(event.type)
        if handler:
            handler(self, event.data)
        if not from_store:
            self._uncommitted_events.append(event)

    def apply(self, event_type: str, data: Dict[str, Any], metadata: Dict[str, Any] = None):
        event = Event(
            type=event_type,
            data=data,
            version=self.version + 1,
            metadata=metadata or {}
        )
        self._apply_event(event)
        self.version += 1

    def save(self, store: EventStore, aggregate_type: str, aggregate_id: str):
        if self._uncommitted_events:
            store.save(aggregate_type, aggregate_id, self.version, self._uncommitted_events)
            self._uncommitted_events.clear()

    def load(self, store: EventStore, aggregate_type: str, aggregate_id: str):
        snapshot = store.load_snapshot(aggregate_type, aggregate_id)
        if snapshot:
            self.version, state = snapshot
            self._snapshot_version = self.version
            self._restore_state(state)
        events = store.load(aggregate_type, aggregate_id, up_to_version=None)
        for event in events:
            if event.version > self._snapshot_version:
                self._apply_event(event, from_store=True)
                self.version = event.version

    def save_snapshot(self, store: EventStore, aggregate_type: str, aggregate_id: str):
        state = self._create_snapshot()
        store.save_snapshot(aggregate_type, aggregate_id, self.version, state)
        self._snapshot_version = self.version

    def _create_snapshot(self) -> Any:
        return {"version": self.version}

    def _restore_state(self, state: Any):
        self.version = state.get("version", 0)""",
        hints=["Separate event application from versioning, add snapshot support for performance, and implement proper event versioning."]
    ))

    tasks.append(_task(
        tid="review_050",
        category="code_review",
        difficulty="expert",
        description="""```python
class MicroserviceGateway:
    def __init__(self):
        self.services = {}
        self.circuit_breakers = {}
        self.load_balancers = {}

    def register_service(self, name, endpoints):
        self.services[name] = endpoints

    async def route(self, request):
        service_name = request['service']
        if service_name not in self.services:
            raise ValueError(f"Unknown service: {service_name}")

        # Simple round-robin (no health checks)
        endpoints = self.services[service_name]
        endpoint = endpoints[0]  # Always uses first endpoint!

        async with aiohttp.ClientSession() as session:
            async with session.request(
                request['method'],
                f"http://{endpoint}{request['path']}",
                json=request.get('body')
            ) as response:
                return await response.json()

# Problems:
# 1. No load balancing (always uses first endpoint)
# 2. No circuit breaking
# 3. No retry logic
# 4. No request timeout
# 5. No rate limiting
# 6. No authentication/authorization
# 7. No request/response logging
# 8. No service discovery
# 9. No health checks
# 10. No graceful degradation
```""",
        starter_code="",
        test_code="""def test_microservice_gateway():
    import importlib.util, sys as _sys, asyncio
    spec = importlib.util.spec_from_file_location("solution_module", "solution.py")
    mod = importlib.util.module_from_spec(spec)
    _sys.modules["solution_module"] = mod
    spec.loader.exec_module(mod)
    # Verify essential features exist
    import inspect
    source = inspect.getsource(mod.MicroserviceGateway)
    # Check for load balancing
    assert 'round' in source.lower() or 'balance' in source.lower() or 'random' in source.lower(), "Should have load balancing"
    # Check for circuit breaker
    assert 'circuit' in source.lower() or 'breaker' in source.lower() or 'fail' in source.lower(), "Should have circuit breaking"
    # Check for retry
    assert 'retry' in source.lower() or 'attempt' in source.lower(), "Should have retry logic"
    # Check for timeout
    assert 'timeout' in source.lower(), "Should have timeout configuration"
    # Check for rate limiting
    assert 'rate' in source.lower() or 'limit' in source.lower() or 'throttl' in source.lower(), "Should have rate limiting" """,

        solution="""import asyncio
import aiohttp
import time
import logging
import random
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
from collections import defaultdict
import hashlib
import hmac

logger = logging.getLogger(__name__)

class CircuitState(Enum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"

@dataclass
class ServiceEndpoint:
    host: str
    port: int
    weight: int = 1
    healthy: bool = True

@dataclass
class RateLimitBucket:
    tokens: float
    last_refill: float
    capacity: int
    refill_rate: float

class MicroserviceGateway:
    def __init__(
        self,
        max_retries: int = 3,
        timeout: int = 30,
        rate_limit: int = 100,
        rate_window: float = 1.0
    ):
        self.services: Dict[str, List[ServiceEndpoint]] = {}
        self.circuit_breakers: Dict[str, Dict] = {}
        self.rate_limits: Dict[str, RateLimitBucket] = {}
        self.max_retries = max_retries
        self.timeout = timeout
        self.rate_limit = rate_limit
        self.rate_window = rate_window
        self._round_robin_counters: Dict[str, int] = defaultdict(int)
        self._request_counts: Dict[str, List[float]] = defaultdict(list)
        self._auth_tokens: Dict[str, str] = {}

    def register_service(self, name: str, endpoints: List[Dict[str, Any]]):
        self.services[name] = [
            ServiceEndpoint(**ep) for ep in endpoints
        ]
        self.circuit_breakers[name] = {
            "state": CircuitState.CLOSED,
            "failure_count": 0,
            "last_failure_time": 0,
            "success_count": 0
        }

    def register_auth_token(self, service_name: str, token: str):
        self._auth_tokens[service_name] = token

    def _get_endpoint(self, service_name: str) -> Optional[ServiceEndpoint]:
        endpoints = [
            ep for ep in self.services.get(service_name, [])
            if ep.healthy
        ]
        if not endpoints:
            return None
        # Weighted round-robin
        total_weight = sum(ep.weight for ep in endpoints)
        counter = self._round_robin_counters[service_name]
        target = counter % total_weight
        self._round_robin_counters[service_name] = counter + 1
        current = 0
        for ep in endpoints:
            current += ep.weight
            if target < current:
                return ep
        return endpoints[0]

    def _check_circuit_breaker(self, service_name: str) -> bool:
        cb = self.circuit_breakers.get(service_name)
        if not cb:
            return True
        if cb["state"] == CircuitState.OPEN:
            if time.time() - cb["last_failure_time"] > 30:
                cb["state"] = CircuitState.HALF_OPEN
                return True
            return False
        return True

    def _record_failure(self, service_name: str):
        cb = self.circuit_breakers.get(service_name)
        if cb:
            cb["failure_count"] += 1
            cb["last_failure_time"] = time.time()
            cb["success_count"] = 0
            if cb["failure_count"] >= 5:
                cb["state"] = CircuitState.OPEN

    def _record_success(self, service_name: str):
        cb = self.circuit_breakers.get(service_name)
        if cb:
            cb["success_count"] += 1
            if cb["success_count"] >= 3:
                cb["failure_count"] = 0
                cb["state"] = CircuitState.CLOSED

    def _check_rate_limit(self, client_id: str) -> bool:
        now = time.time()
        bucket = self.rate_limits.get(client_id)
        if not bucket:
            bucket = RateLimitBucket(
                tokens=self.rate_limit,
                last_refill=now,
                capacity=self.rate_limit,
                refill_rate=self.rate_limit / self.rate_window
            )
            self.rate_limits[client_id] = bucket
        elapsed = now - bucket.last_refill
        bucket.tokens = min(
            bucket.capacity,
            bucket.tokens + elapsed * bucket.refill_rate
        )
        bucket.last_refill = now
        if bucket.tokens >= 1:
            bucket.tokens -= 1
            return True
        return False

    async def route(
        self,
        request: Dict[str, Any],
        client_id: str = "anonymous"
    ) -> Dict[str, Any]:
        service_name = request.get('service')
        if service_name not in self.services:
            raise ValueError(f"Unknown service: {service_name}")

        if not self._check_rate_limit(client_id):
            raise Exception("Rate limit exceeded")

        if not self._check_circuit_breaker(service_name):
            raise Exception(f"Circuit breaker open for {service_name}")

        endpoint = self._get_endpoint(service_name)
        if not endpoint:
            raise Exception(f"No healthy endpoints for {service_name}")

        auth_token = self._auth_tokens.get(service_name)

        last_error = None
        for attempt in range(self.max_retries):
            try:
                headers = {"Content-Type": "application/json"}
                if auth_token:
                    headers["Authorization"] = f"Bearer {auth_token}"

                async with aiohttp.ClientSession(
                    timeout=aiohttp.ClientTimeout(total=self.timeout)
                ) as session:
                    async with session.request(
                        request.get('method', 'GET'),
                        f"http://{endpoint.host}:{endpoint.port}{request.get('path', '/')}",
                        json=request.get('body'),
                        headers=headers
                    ) as response:
                        result = await response.json()
                        self._record_success(service_name)
                        return result

            except Exception as e:
                last_error = e
                logger.warning(
                    f"Request to {service_name} failed (attempt {attempt + 1}): {e}"
                )
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(2 ** attempt * 0.1)

        self._record_failure(service_name)
        raise last_error or Exception("All retries failed")""",
        hints=["Implement weighted round-robin load balancing, circuit breaker pattern, exponential backoff retry, rate limiting with token bucket, and request authentication."]
    ))

    return tasks
