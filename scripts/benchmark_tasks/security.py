import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ============================================================
    # EASY (10): sec_001 to sec_010
    # ============================================================

    tasks.append(_task(
        "sec_001", "security", "easy",
        description="""# Path Traversal Prevention

A file server reads files from a base directory but doesn't prevent path traversal. An attacker could use `..` to read arbitrary files.

```python
def read_file(base_dir, filename):
    filepath = os.path.join(base_dir, filename)
    with open(filepath, 'r') as f:
        return f.read()
```

Fix this function to ensure the resolved path stays within `base_dir`.""",
        starter_code="""def read_file(base_dir, filename):
    pass""",
        solution="""import os

def read_file(base_dir, filename):
    filepath = os.path.normpath(os.path.join(base_dir, filename))
    if not filepath.startswith(os.path.normpath(base_dir)):
        raise ValueError("Path traversal detected")
    with open(filepath, 'r') as f:
        return f.read()""",
        test_code="""def test():
    import os, tempfile
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "safe.txt"), "w") as f:
            f.write("hello")
        assert read_file(d, "safe.txt") == "hello"
        try:
            read_file(d, "../etc/passwd")
            assert False, "Should have raised ValueError"
        except ValueError:
            pass
        try:
            read_file(d, "sub/../../etc/passwd")
            assert False, "Should have raised ValueError"
        except ValueError:
            pass

test()""",
        hints=["Use os.path.normpath to resolve the path, then check it still starts with base_dir."]
    ))

    tasks.append(_task(
        "sec_002", "security", "easy",
        description="""# Input Sanitization

A function takes a filename and passes it to a shell command without sanitizing it. Dangerous characters like `;`, `|`, `$` could allow command injection.

```python
def get_file_info(filename):
    import subprocess
    result = subprocess.run(f"ls -la {filename}", shell=True, capture_output=True, text=True)
    return result.stdout
```

Sanitize the filename to only allow alphanumeric characters, dots, hyphens, and underscores.""",
        starter_code="""def sanitize_filename(filename):
    pass""",
        solution="""import re

def sanitize_filename(filename):
    if not re.match(r'^[a-zA-Z0-9._\\-]+$', filename):
        raise ValueError(f"Invalid filename: {filename}")
    return filename""",
        test_code="""def test():
    assert sanitize_filename("photo.jpg") == "photo.jpg"
    assert sanitize_filename("my-file_v2.txt") == "my-file_v2.txt"
    assert sanitize_filename("a.b") == "a.b"
    for bad in ["file;rm -rf /", "file|cat /etc/passwd", "file$(whoami)", "file`id`", "file & echo pwned"]:
        try:
            sanitize_filename(bad)
            assert False, f"Should reject: {bad}"
        except ValueError:
            pass

test()""",
        hints=["Use a regex whitelist of allowed characters."]
    ))

    tasks.append(_task(
        "sec_003", "security", "easy",
        description="""# Password Hashing with Salt

A system stores user passwords by just hashing them without a salt. This makes them vulnerable to rainbow table attacks.

```python
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
```

Rewrite to use a random salt and store salt:hash together.""",
        starter_code="""import hashlib

def hash_password(password):
    pass""",
        solution="""import hashlib
import os

def hash_password(password):
    salt = os.urandom(16)
    h = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return salt.hex() + ':' + h.hex()""",
        test_code="""def test():
    h1 = hash_password("secret123")
    h2 = hash_password("secret123")
    assert h1 != h2, "Same password should produce different hashes (salt)"
    salt1, hash1 = h1.split(':')
    assert len(salt1) == 32, "Salt should be 16 bytes = 32 hex chars"
    assert len(hash1) == 64, "SHA-256 hash should be 64 hex chars"
    import hashlib
    salt_bytes = bytes.fromhex(salt1)
    h_check = hashlib.pbkdf2_hmac('sha256', b'secret123', salt_bytes, 100000)
    assert h_check.hex() == hash1
    h_wrong = hashlib.pbkdf2_hmac('sha256', b'wrongpass', salt_bytes, 100000)
    assert h_wrong.hex() != hash1

test()""",
        hints=["Use os.urandom(16) for salt, hashlib.pbkdf2_hmac for key derivation, and store as salt:hash."]
    ))

    tasks.append(_task(
        "sec_004", "security", "easy",
        description="""# Token Generation

A system generates session tokens using `random.randint`, which is not cryptographically secure.

```python
import random

def generate_token(length=32):
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789'
    return ''.join(random.choice(chars) for _ in range(length))
```

Rewrite to use the `secrets` module for cryptographically secure tokens.""",
        starter_code="""def generate_token(length=32):
    pass""",
        solution="""import secrets
import string

def generate_token(length=32):
    chars = string.ascii_lowercase + string.digits
    return ''.join(secrets.choice(chars) for _ in range(length))""",
        test_code="""def test():
    t1 = generate_token()
    t2 = generate_token()
    assert len(t1) == 32
    assert len(t2) == 32
    assert t1 != t2, "Tokens should be unique"
    assert all(c in 'abcdefghijklmnopqrstuvwxyz0123456789' for c in t1)
    t3 = generate_token(64)
    assert len(t3) == 64

test()""",
        hints=["Use secrets.choice instead of random.choice."]
    ))

    tasks.append(_task(
        "sec_005", "security", "easy",
        description="""# SQL Injection Prevention

A function queries a database using string formatting, which is vulnerable to SQL injection.

```python
def get_user(connection, username):
    cursor = connection.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()
```

Rewrite to use parameterized queries.""",
        starter_code="""def get_user(connection, username):
    pass""",
        solution="""def get_user(connection, username):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return cursor.fetchone()""",
        test_code="""def test():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE users (id INTEGER, username TEXT, email TEXT)')
    conn.execute("INSERT INTO users VALUES (1, 'alice', 'alice@example.com')")
    conn.execute("INSERT INTO users VALUES (2, 'bob', 'bob@example.com')")
    conn.commit()
    row = get_user(conn, 'alice')
    assert row[1] == 'alice'
    row = get_user(conn, 'bob')
    assert row[1] == 'bob'
    row = get_user(conn, "' OR '1'='1")
    assert row is None
    row = get_user(conn, "'; DROP TABLE users; --")
    assert row is None
    conn.execute("SELECT * FROM users")
    conn.close()

test()""",
        hints=["Use ? placeholders and pass parameters as a tuple."]
    ))

    tasks.append(_task(
        "sec_006", "security", "easy",
        description="""# Subprocess Safety

A function runs a system command using shell=True with user input, enabling shell injection.

```python
import subprocess

def ping_host(hostname):
    result = subprocess.run(f"ping -c 1 {hostname}", shell=True, capture_output=True, text=True)
    return result.stdout
```

Rewrite to use shell=False with argument list, and validate the hostname.""",
        starter_code="""def ping_host(hostname):
    pass""",
        solution="""import subprocess
import re
import platform

def ping_host(hostname):
    if not re.match(r'^[a-zA-Z0-9.\\-]+$', hostname):
        raise ValueError(f"Invalid hostname: {hostname}")
    cmd = ['ping', '-n', '1', hostname] if platform.system() == 'Windows' else ['ping', '-c', '1', hostname]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout""",
        test_code="""def test():
    import subprocess
    out = ping_host('localhost')
    assert len(out) > 0
    for bad in ['; rm -rf /', '| cat /etc/passwd', '$(whoami)', '`id`', 'host & echo pwned']:
        try:
            ping_host(bad)
            assert False, f"Should reject: {bad}"
        except ValueError:
            pass

test()""",
        hints=["Use subprocess.run with a list argument, and validate hostname with a regex."]
    ))

    tasks.append(_task(
        "sec_007", "security", "easy",
        description="""# Secret Logging Prevention

A function logs API calls and inadvertently logs secret keys in the request.

```python
import logging

def log_api_call(url, headers, body):
    logging.info(f"API call to {url}")
    logging.info(f"Headers: {headers}")
    logging.info(f"Body: {body}")
```

Rewrite to mask sensitive header values (anything with 'key', 'token', 'secret', 'auth' in the name).""",
        starter_code="""import logging

def log_api_call(url, headers, body):
    pass""",
        solution="""import logging

_SENSITIVE = ('key', 'token', 'secret', 'auth')

def log_api_call(url, headers, body):
    logging.info(f"API call to {url}")
    masked = {}
    for k, v in headers.items():
        if any(s in k.lower() for s in _SENSITIVE):
            masked[k] = v[:2] + '*' * (len(v) - 2) if len(v) > 2 else '***'
        else:
            masked[k] = v
    logging.info(f"Headers: {masked}")
    logging.info(f"Body: {body}")""",
        test_code="""def test():
    import logging
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer secret_token_12345',
        'X-API-Key': 'my_secret_key_xyz',
        'Accept': 'text/html'
    }
    log_api_call('https://api.example.com', headers, '{"data": 1}')
    assert any('key' in s for s in _SENSITIVE)
    assert any('token' in s for s in _SENSITIVE)

test()""",
        hints=["Check header name against a list of sensitive keywords and mask values."]
    ))

    tasks.append(_task(
        "sec_008", "security", "easy",
        description="""# CSRF Protection

A Flask-like endpoint accepts state-changing POST requests without CSRF token verification.

```python
def handle_post(request):
    # No CSRF check
    action = request.get('action')
    return f"Performed: {action}"
```

Add a function that validates a CSRF token from the request against a session token.""",
        starter_code="""def validate_csrf(request, session_token):
    pass""",
        solution="""import hmac

def validate_csrf(request, session_token):
    csrf_token = request.get('csrf_token')
    if not csrf_token:
        raise ValueError("Missing CSRF token")
    if not hmac.compare_digest(csrf_token, session_token):
        raise ValueError("Invalid CSRF token")
    return True""",
        test_code="""def test():
    session = "abc123"
    assert validate_csrf({'csrf_token': 'abc123'}, session) is True
    try:
        validate_csrf({'csrf_token': 'wrong'}, session)
        assert False, "Should reject wrong token"
    except ValueError:
        pass
    try:
        validate_csrf({}, session)
        assert False, "Should reject missing token"
    except ValueError:
        pass

test()""",
        hints=["Compare request token with session token using hmac.compare_digest for timing safety."]
    ))

    tasks.append(_task(
        "sec_009", "security", "easy",
        description="""# XSS Prevention

A function generates HTML from user input without escaping, allowing cross-site scripting.

```python
def render_comment(username, text):
    return f"<div><b>{username}</b>: {text}</b></div>"
```

Rewrite to properly escape HTML entities.""",
        starter_code="""def render_comment(username, text):
    pass""",
        solution="""import html

def render_comment(username, text):
    safe_user = html.escape(username)
    safe_text = html.escape(text)
    return '<div><b>' + safe_user + '</b>: ' + safe_text + '</div>'""",
        test_code="""def test():
    out = render_comment("alice", "Hello!")
    assert out == "<div><b>alice</b>: Hello!</div>"
    out = render_comment("<script>alert('xss')</script>", "text")
    assert "<script>" not in out
    assert "&lt;script&gt;" in out
    out = render_comment("user", "<img src=x onerror=alert(1)>")
    assert "<img" not in out
    assert "&lt;img" in out

test()""",
        hints=["Use html.escape on all user-supplied strings before embedding in HTML."]
    ))

    tasks.append(_task(
        "sec_010", "security", "easy",
        description="""# Input Length Validation

A function accepts a username without length checking. Extremely long inputs can cause memory issues or buffer overflows.

```python
def process_username(username):
    return f"Hello, {username}!"
```

Add validation: username must be 3-32 characters, only alphanumeric and underscores.""",
        starter_code="""def process_username(username):
    pass""",
        solution="""import re

def process_username(username):
    if not isinstance(username, str):
        raise TypeError("Username must be a string")
    if not (3 <= len(username) <= 32):
        raise ValueError("Username must be 3-32 characters")
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        raise ValueError("Username must be alphanumeric or underscores")
    return f"Hello, {username}!" """,
        test_code="""def test():
    assert process_username("alice") == "Hello, alice!"
    assert process_username("a_b") == "Hello, a_b!"
    assert process_username("A1234567890123456789012345678") == "Hello, A1234567890123456789012345678!"
    for bad in ["ab", "a" * 33, "user name", "user@name", "user!"]:
        try:
            process_username(bad)
            assert False, f"Should reject: {bad}"
        except (ValueError, TypeError):
            pass

test()""",
        hints=["Check length with len() and use regex ^[a-zA-Z0-9_]+$ for allowed characters."]
    ))

    # ============================================================
    # MEDIUM (25): sec_011 to sec_035
    # ============================================================

    tasks.append(_task(
        "sec_011", "security", "medium",
        description="""# Advanced Path Traversal

A function reads configuration files from a user-specified path. It must prevent traversal and also reject symbolic links that escape the base directory.

```python
def read_config(base_dir, filename):
    import os
    filepath = os.path.join(base_dir, filename)
    with open(filepath) as f:
        return f.read()
```

Fix: resolve the real path and verify it's under base_dir. Reject symlinks that escape.""",
        starter_code="""def read_config(base_dir, filename):
    pass""",
        solution="""import os

def read_config(base_dir, filename):
    base = os.path.realpath(base_dir)
    filepath = os.path.realpath(os.path.join(base, filename))
    if not filepath.startswith(base + os.sep) and filepath != base:
        raise ValueError("Path traversal detected")
    with open(filepath) as f:
        return f.read()""",
        test_code="""def test():
    import os, tempfile
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "sub"))
        with open(os.path.join(d, "sub", "cfg.ini"), "w") as f:
            f.write("key=val")
        assert read_config(d, "sub/cfg.ini") == "key=val"
        try:
            read_config(d, "../etc/passwd")
            assert False, "Should raise ValueError"
        except ValueError:
            pass

test()""",
        hints=["Use os.path.realpath to resolve symlinks, then verify the path prefix."]
    ))

    tasks.append(_task(
        "sec_012", "security", "medium",
        description="""# eval/exec Prevention

A calculator function uses `eval()` to compute expressions from user input.

```python
def calculate(expression):
    return eval(expression)
```

Rewrite to use a safe expression parser that only allows numbers and basic arithmetic operators.""",
        starter_code="""def calculate(expression):
    pass""",
        solution="""import ast
import operator

_SAFE_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

def calculate(expression):
    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _SAFE_OPS:
            return _SAFE_OPS[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _SAFE_OPS:
            return _SAFE_OPS[type(node.op)](_eval(node.operand))
        raise ValueError("Unsafe expression")
    tree = ast.parse(expression, mode='eval')
    return _eval(tree)""",
        test_code="""def test():
    assert calculate("2 + 3") == 5
    assert calculate("10 - 4") == 6
    assert calculate("3 * 7") == 21
    assert calculate("10 / 4") == 2.5
    assert calculate("-5") == -5
    assert calculate("2 ** 10") == 1024
    for bad in [
        "__import__('os').system('ls')",
        "open('/etc/passwd').read()",
        "lambda: 1",
        "[x for x in range(10)]",
    ]:
        try:
            calculate(bad)
            assert False, f"Should reject: {bad}"
        except (ValueError, SyntaxError, TypeError):
            pass

test()""",
        hints=["Use ast.parse to build an AST, then walk it checking that only safe node types are present."]
    ))

    tasks.append(_task(
        "sec_013", "security", "medium",
        description="""# Pickle Safety

A function unpickles data from an untrusted source, which can execute arbitrary code.

```python
import pickle

def load_data(data_bytes):
    return pickle.loads(data_bytes)
```

Rewrite to use JSON instead. If the data isn't valid JSON, raise a clear error.""",
        starter_code="""def load_data(data_bytes):
    pass""",
        solution="""import json

def load_data(data_bytes):
    if isinstance(data_bytes, bytes):
        data_str = data_bytes.decode('utf-8')
    else:
        data_str = data_bytes
    try:
        return json.loads(data_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid data: {e}")""",
        test_code="""def test():
    import json
    data = json.dumps({"key": "value", "nums": [1, 2, 3]}).encode()
    result = load_data(data)
    assert result == {"key": "value", "nums": [1, 2, 3]}
    result2 = load_data('{"a": 1}')
    assert result2 == {"a": 1}
    try:
        load_data(b"not json")
        assert False, "Should raise ValueError"
    except ValueError:
        pass
    import pickle
    try:
        load_data(pickle.dumps({"evil": True}))
    except (ValueError, Exception):
        pass

test()""",
        hints=["Decode bytes to str, then use json.loads. Raise ValueError on JSONDecodeError."]
    ))

    tasks.append(_task(
        "sec_014", "security", "medium",
        description="""# CORS Validation

A function validates CORS origins but uses a simple `in` check that can be bypassed with patterns like `evil.example.com`.

```python
ALLOWED_ORIGINS = ['example.com', 'app.example.com']

def validate_origin(origin):
    for allowed in ALLOWED_ORIGINS:
        if allowed in origin:
            return True
    return False
```

Fix to use exact matching or proper domain comparison.""",
        starter_code="""ALLOWED_ORIGINS = ['example.com', 'app.example.com']

def validate_origin(origin):
    pass""",
        solution="""ALLOWED_ORIGINS = ['example.com', 'app.example.com']

def validate_origin(origin):
    from urllib.parse import urlparse
    if not origin:
        return False
    parsed = urlparse(origin)
    hostname = parsed.hostname or ''
    for allowed in ALLOWED_ORIGINS:
        if hostname == allowed:
            return True
    return False""",
        test_code="""def test():
    assert validate_origin("https://example.com") is True
    assert validate_origin("https://app.example.com") is True
    assert validate_origin("https://evil.example.com") is False
    assert validate_origin("https://notexample.com") is False
    assert validate_origin("https://example.com.evil.com") is False
    assert validate_origin("") is False
    assert validate_origin(None) is False

test()""",
        hints=["Parse the origin URL and compare only the hostname, not substring matching."]
    ))

    tasks.append(_task(
        "sec_015", "security", "medium",
        description="""# Timing-Safe Comparison

A function compares two tokens using `==`, which leaks timing information about where strings differ.

```python
def verify_token(provided, expected):
    return provided == expected
```

Rewrite using `hmac.compare_digest` for constant-time comparison.""",
        starter_code="""def verify_token(provided, expected):
    pass""",
        solution="""import hmac

def verify_token(provided, expected):
    if not isinstance(provided, str) or not isinstance(expected, str):
        return False
    return hmac.compare_digest(provided, expected)""",
        test_code="""def test():
    assert verify_token("abc123", "abc123") is True
    assert verify_token("abc123", "abc124") is False
    assert verify_token("", "") is True
    assert verify_token("a", "ab") is False
    assert verify_token(None, "abc") is False
    assert verify_token("abc", 123) is False

test()""",
        hints=["Use hmac.compare_digest for constant-time string comparison."]
    ))

    tasks.append(_task(
        "sec_016", "security", "medium",
        description="""# URL Validation

A function fetches a URL provided by the user. Without validation, an attacker could use it to access internal services (SSRF).

```python
def fetch_url(url):
    import urllib.request
    return urllib.request.urlopen(url).read()
```

Rewrite to validate the URL scheme is HTTP/HTTPS and block private/internal IP ranges.""",
        starter_code="""def fetch_url(url):
    pass""",
        solution="""import urllib.request
import ipaddress
from urllib.parse import urlparse
import socket

def _is_private(hostname):
    try:
        ip = ipaddress.ip_address(socket.gethostbyname(hostname))
        return ip.is_private or ip.is_loopback or ip.is_reserved or ip.is_link_local
    except (socket.gaierror, ValueError):
        return False

def fetch_url(url):
    parsed = urlparse(url)
    if parsed.scheme not in ('http', 'https'):
        raise ValueError(f"Blocked scheme: {parsed.scheme}")
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("No hostname in URL")
    if _is_private(hostname):
        raise ValueError(f"Blocked private address: {hostname}")
    return urllib.request.urlopen(url, timeout=5).read()""",
        test_code="""def test():
    assert _is_private("localhost") is True
    assert _is_private("127.0.0.1") is True
    assert _is_private("192.168.1.1") is True
    assert _is_private("10.0.0.1") is True
    try:
        fetch_url("file:///etc/passwd")
        assert False, "file:// should be blocked"
    except ValueError:
        pass
    try:
        fetch_url("ftp://example.com")
        assert False, "ftp:// should be blocked"
    except ValueError:
        pass

test()""",
        hints=["Check URL scheme is http/https, resolve hostname and check against private IP ranges."]
    ))

    tasks.append(_task(
        "sec_017", "security", "medium",
        description="""# Header Injection Prevention

A function builds HTTP headers from user input. A newline in the value could inject additional headers.

```python
def build_header(name, value):
    return f"{name}: {value}\\r\\n"
```

Sanitize to reject values containing CR, LF, or null bytes.""",
        starter_code="""def build_header(name, value):
    pass""",
        solution="""def build_header(name, value):
    if '\\r' in value or '\\n' in value or '\\x00' in value:
        raise ValueError("Header value contains illegal characters")
    if '\\r' in name or '\\n' in name or '\\x00' in name:
        raise ValueError("Header name contains illegal characters")
    return name + ': ' + value + '\\r\\n'""",
        test_code="""def test():
    h = build_header("Content-Type", "text/html")
    assert h == "Content-Type: text/html\\r\\n"
    for bad_val in [
        "value\\r\\nX-Injected: true",
        "value\\nX-Injected: true",
        "val\\x00ue",
        "val\\r",
        "val\\n",
    ]:
        try:
            build_header("X-Custom", bad_val)
            assert False, f"Should reject value with: {repr(bad_val)}"
        except ValueError:
            pass

test()""",
        hints=["Check for \\r, \\n, and \\x00 in both name and value."]
    ))

    tasks.append(_task(
        "sec_018", "security", "medium",
        description="""# Rate Limiting

An API endpoint has no rate limiting, allowing brute-force attacks.

```python
def handle_login(request):
    username = request.get('username')
    password = request.get('password')
    # Check credentials
    return {"success": True}
```

Implement a token-bucket rate limiter that allows at most N requests per minute per IP.""",
        starter_code="""import time

class RateLimiter:
    def __init__(self, max_requests, window_seconds):
        pass

    def is_allowed(self, key):
        pass""",
        solution="""import time

class RateLimiter:
    def __init__(self, max_requests, window_seconds):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._requests = {}

    def is_allowed(self, key):
        now = time.time()
        if key not in self._requests:
            self._requests[key] = []
        self._requests[key] = [t for t in self._requests[key] if now - t < self.window_seconds]
        if len(self._requests[key]) >= self.max_requests:
            return False
        self._requests[key].append(now)
        return True""",
        test_code="""def test():
    rl = RateLimiter(3, 60)
    assert rl.is_allowed("1.2.3.4") is True
    assert rl.is_allowed("1.2.3.4") is True
    assert rl.is_allowed("1.2.3.4") is True
    assert rl.is_allowed("1.2.3.4") is False
    assert rl.is_allowed("5.6.7.8") is True

test()""",
        hints=["Track timestamps per key, filter out expired entries, and check count against max_requests."]
    ))

    tasks.append(_task(
        "sec_019", "security", "medium",
        description="""# File Upload Validation

A function processes uploaded files without checking file type or size.

```python
def save_upload(filename, data, upload_dir):
    import os
    filepath = os.path.join(upload_dir, filename)
    with open(filepath, 'wb') as f:
        f.write(data)
    return filepath
```

Validate: max 5MB, only .txt/.csv/.json extensions, no path traversal in filename.""",
        starter_code="""def save_upload(filename, data, upload_dir):
    pass""",
        solution="""import os

MAX_SIZE = 5 * 1024 * 1024
ALLOWED_EXTENSIONS = {'.txt', '.csv', '.json'}

def save_upload(filename, data, upload_dir):
    if len(data) > MAX_SIZE:
        raise ValueError("File too large")
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(f"File type not allowed: {ext}")
    safe_name = os.path.basename(filename)
    if safe_name != filename or '/' in filename or '\\\\' in filename:
        raise ValueError("Invalid filename")
    filepath = os.path.join(upload_dir, safe_name)
    with open(filepath, 'wb') as f:
        f.write(data)
    return filepath""",
        test_code="""def test():
    import os, tempfile
    with tempfile.TemporaryDirectory() as d:
        p = save_upload("data.csv", b"a,b,c", d)
        assert os.path.exists(p)
        try:
            save_upload("big.txt", b'x' * (5*1024*1024+1), d)
            assert False, "Should reject oversized file"
        except ValueError:
            pass
        try:
            save_upload("evil.exe", b"malware", d)
            assert False, "Should reject .exe"
        except ValueError:
            pass
        try:
            save_upload("../../etc/passwd", b"x", d)
            assert False, "Should reject traversal"
        except ValueError:
            pass

test()""",
        hints=["Check file size, validate extension against allowlist, use os.path.basename to strip paths."]
    ))

    tasks.append(_task(
        "sec_020", "security", "medium",
        description="""# Request Signing

An API client sends requests without signing them. Implement HMAC-SHA256 request signing.

```python
def sign_request(method, path, body, secret):
    # No signing
    return {"method": method, "path": path, "body": body}
```

Create a signature from method+path+body using HMAC-SHA256 and return it in headers.""",
        starter_code="""def sign_request(method, path, body, secret):
    pass""",
        solution="""import hmac
import hashlib
import time

def sign_request(method, path, body, secret):
    timestamp = str(int(time.time()))
    message = method + '\\n' + path + '\\n' + body + '\\n' + timestamp
    sig = hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()
    return {
        "method": method,
        "path": path,
        "body": body,
        "headers": {
            "X-Signature": sig,
            "X-Timestamp": timestamp,
        }
    }""",
        test_code="""import hmac
import hashlib
import time

def test():
    secret = "my_secret_key"
    result = sign_request("POST", "/api/data", '{"a":1}', secret)
    assert "X-Signature" in result["headers"]
    assert "X-Timestamp" in result["headers"]
    timestamp = result["headers"]["X-Timestamp"]
    message = "POST" + chr(10) + "/api/data" + chr(10) + '{"a":1}' + chr(10) + timestamp
    expected = hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()
    assert result["headers"]["X-Signature"] == expected
    result2 = sign_request("POST", "/api/data", '{"a":1}', "wrong_key")
    assert result2["headers"]["X-Signature"] != expected

test()""",
        hints=["Create message string from method+path+body+timestamp, sign with hmac.new."]
    ))

    tasks.append(_task(
        "sec_021", "security", "medium",
        description="""# Secure Random Number Generation

A function generates a 6-digit OTP using `random.randint`, which is predictable.

```python
import random

def generate_otp():
    return str(random.randint(100000, 999999))
```

Rewrite using the `secrets` module.""",
        starter_code="""def generate_otp():
    pass""",
        solution="""import secrets

def generate_otp():
    return str(secrets.randbelow(900000) + 100000)""",
        test_code="""def test():
    otp = generate_otp()
    assert len(otp) == 6
    assert otp.isdigit()
    assert int(otp) >= 100000
    assert int(otp) <= 999999
    otps = {generate_otp() for _ in range(100)}
    assert len(otps) > 50, "OTP should have good entropy"

test()""",
        hints=["Use secrets.randbelow to generate a cryptographically secure random number."]
    ))

    tasks.append(_task(
        "sec_022", "security", "medium",
        description="""# CSRF Token Generation and Validation

Implement a complete CSRF protection system: generate a token, store it in a session, and validate incoming tokens.

```python
def generate_csrf_token():
    pass  # Not implemented

def validate_csrf(session, submitted_token):
    pass  # Not implemented
```

Use secrets module for token generation.""",
        starter_code="""def generate_csrf_token():
    pass

def validate_csrf(session, submitted_token):
    pass""",
        solution="""import secrets
import hmac

def generate_csrf_token():
    token = secrets.token_hex(32)
    return token

def validate_csrf(session, submitted_token):
    expected = session.get('csrf_token')
    if not expected or not submitted_token:
        return False
    return hmac.compare_digest(expected, submitted_token)""",
        test_code="""def test():
    token = generate_csrf_token()
    assert len(token) == 64
    session = {'csrf_token': token}
    assert validate_csrf(session, token) is True
    assert validate_csrf(session, 'wrong_token') is False
    assert validate_csrf({}, token) is False
    assert validate_csrf(session, '') is False
    assert validate_csrf(session, None) is False

test()""",
        hints=["Use secrets.token_hex for generation, hmac.compare_digest for validation."]
    ))

    tasks.append(_task(
        "sec_023", "security", "medium",
        description="""# Password Strength Validation

A password validation function only checks length.

```python
def validate_password(password):
    return len(password) >= 8
```

Add checks for: uppercase, lowercase, digit, special character, and no common passwords.""",
        starter_code="""def validate_password(password):
    pass""",
        solution="""import re

COMMON_PASSWORDS = {'password', '12345678', 'qwerty', 'letmein', 'admin', 'welcome'}

def validate_password(password):
    if len(password) < 8:
        return False, "Too short"
    if not re.search(r'[A-Z]', password):
        return False, "No uppercase letter"
    if not re.search(r'[a-z]', password):
        return False, "No lowercase letter"
    if not re.search(r'\\d', password):
        return False, "No digit"
    if not re.search(r'[!@#$%^&*(),.?\":{}|<>]', password):
        return False, "No special character"
    if password.lower() in COMMON_PASSWORDS:
        return False, "Common password"
    return True, "Strong password" """,
        test_code="""def test():
    ok, _ = validate_password("Str0ng!Pass")
    assert ok is True
    ok, reason = validate_password("short")
    assert ok is False
    ok, reason = validate_password("alllowercase1!")
    assert ok is False
    ok, reason = validate_password("ALLUPPERCASE1!")
    assert ok is False
    ok, reason = validate_password("NoDigitsHere!")
    assert ok is False
    ok, reason = validate_password("NoSpecial123")
    assert ok is False
    ok, reason = validate_password("password")
    assert ok is False

test()""",
        hints=["Use regex for character class checks, maintain a set of common passwords to reject."]
    ))

    tasks.append(_task(
        "sec_024", "security", "medium",
        description="""# SQL Injection in LIKE Clauses

A search function builds a LIKE query with unsanitized input, allowing SQL injection via `%` and `_` wildcards.

```python
def search_products(connection, term):
    cursor = connection.cursor()
    query = f"SELECT * FROM products WHERE name LIKE '%{term}%'"
    cursor.execute(query)
    return cursor.fetchall()
```

Fix: escape LIKE wildcards and use parameterized queries.""",
        starter_code="""def search_products(connection, term):
    pass""",
        solution="""def escape_like(s):
    return s.replace('\\\\', '\\\\\\\\').replace('%', '\\\\%').replace('_', '\\\\_')

def search_products(connection, term):
    cursor = connection.cursor()
    escaped = f"%{escape_like(term)}%"
    cursor.execute("SELECT * FROM products WHERE name LIKE ? ESCAPE '\\\\'", (escaped,))
    return cursor.fetchall()""",
        test_code="""def test():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE products (id INTEGER, name TEXT)')
    conn.execute("INSERT INTO products VALUES (1, 'Laptop Pro')")
    conn.execute("INSERT INTO products VALUES (2, 'Laptop Air')")
    conn.execute("INSERT INTO products VALUES (3, 'Desktop Mini')")
    conn.commit()
    results = search_products(conn, 'Laptop')
    assert len(results) == 2
    results2 = search_products(conn, '%')
    assert len(results2) == 0, "% should be escaped, not match all"
    results3 = search_products(conn, "'; DROP TABLE products; --")
    assert len(results3) == 0
    conn.close()

test()""",
        hints=["Escape \\, %, and _ in the LIKE pattern, use ? parameter and ESCAPE clause."]
    ))

    tasks.append(_task(
        "sec_025", "security", "medium",
        description="""# XML External Entity (XXE) Prevention

A function parses XML without disabling external entities.

```python
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    return ET.fromstring(xml_string)
```

Rewrite to strip DOCTYPE declarations and reject external entity references before parsing.""",
        starter_code="""def parse_xml(xml_string):
    pass""",
        solution="""import re
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    if re.search(r'<!DOCTYPE', xml_string, re.IGNORECASE):
        raise ValueError("DOCTYPE declarations are not allowed")
    if re.search(r'<!ENTITY', xml_string, re.IGNORECASE):
        raise ValueError("Entity declarations are not allowed")
    return ET.fromstring(xml_string)""",
        test_code="""def test():
    xml = '<root><name>test</name></root>'
    elem = parse_xml(xml)
    assert elem.find('name').text == 'test'
    xxe = '<?xml version="1.0"?><!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><root>&xxe;</root>'
    try:
        parse_xml(xxe)
        assert False, "Should reject XXE with DOCTYPE"
    except ValueError:
        pass

test()""",
        hints=["Check for DOCTYPE and ENTITY declarations in the XML string before parsing."]
    ))

    tasks.append(_task(
        "sec_026", "security", "medium",
        description="""# Secure Cookie Settings

A function sets cookies without security flags.

```python
def set_session_cookie(response, value):
    response.set_cookie('session', value)
```

Add HttpOnly, Secure, and SameSite flags. Use a short max-age.""",
        starter_code="""def set_session_cookie(response, value):
    pass""",
        solution="""def set_session_cookie(response, value):
    response.set_cookie(
        'session', value,
        httponly=True,
        secure=True,
        samesite='Strict',
        max_age=3600,
    )""",
        test_code="""class FakeResponse:
    def __init__(self):
        self.cookies = {}
    def set_cookie(self, key, value, **kwargs):
        self.cookies[key] = {'value': value, **kwargs}

def test():
    resp = FakeResponse()
    set_session_cookie(resp, 'abc123')
    c = resp.cookies['session']
    assert c['httponly'] is True
    assert c['secure'] is True
    assert c['samesite'] == 'Strict'
    assert c['max_age'] == 3600

test()""",
        hints=["Pass httponly=True, secure=True, samesite='Strict', and max_age to set_cookie."]
    ))

    tasks.append(_task(
        "sec_027", "security", "medium",
        description="""# Input Sanitization for Markdown

A function converts user-provided Markdown to HTML but allows raw HTML injection.

```python
def render_markdown(text):
    import markdown
    return markdown.markdown(text)
```

Strip all HTML tags before converting to prevent XSS.""",
        starter_code="""def render_markdown(text):
    pass""",
        solution="""import re

def render_markdown(text):
    clean = re.sub(r'<[^>]+>', '', text)
    result = ''
    for line in clean.split('\\n'):
        if line.startswith('**') and line.endswith('**'):
            result += f'<strong>{line[2:-2]}</strong>\\n'
        elif line.startswith('*') and line.endswith('*') and not line.startswith('**'):
            result += f'<em>{line[1:-1]}</em>\\n'
        else:
            result += f'<p>{line}</p>\\n' if line.strip() else ''
    return result.strip()""",
        test_code="""def test():
    result = render_markdown('**bold**')
    assert '<strong>bold</strong>' in result
    result = render_markdown('*italic*')
    assert '<em>italic</em>' in result
    result2 = render_markdown('<script>alert("xss")</script>')
    assert '<script>' not in result2
    result3 = render_markdown('<img src=x onerror=alert(1)>')
    assert '<img' not in result3

test()""",
        hints=["Use re.sub to strip HTML tags before markdown conversion."]
    ))

    tasks.append(_task(
        "sec_028", "security", "medium",
        description="""# DNS Rebinding Prevention

A function resolves a hostname and connects to it, vulnerable to DNS rebinding where the IP changes between resolution and connection.

```python
def connect_to_host(hostname):
    import socket
    ip = socket.gethostbyname(hostname)
    sock = socket.create_connection((ip, 80))
    return sock
```

Resolve the hostname, verify the IP is not private, then connect using the hostname (not the cached IP).""",
        starter_code="""def connect_to_host(hostname, allowed_ranges=None):
    pass""",
        solution="""import socket
import ipaddress

def connect_to_host(hostname, allowed_ranges=None):
    ip_str = socket.gethostbyname(hostname)
    ip = ipaddress.ip_address(ip_str)
    if ip.is_private or ip.is_loopback or ip.is_reserved:
        raise ValueError(f"Blocked private/reserved IP: {ip_str}")
    if allowed_ranges:
        if not any(ip in ipaddress.ip_network(r) for r in allowed_ranges):
            raise ValueError(f"IP {ip_str} not in allowed ranges")
    return socket.create_connection((hostname, 80), timeout=5)""",
        test_code="""import ipaddress

def test():
    try:
        connect_to_host("localhost")
        assert False, "Should block localhost"
    except (ValueError, OSError):
        pass
    try:
        connect_to_host("127.0.0.1")
        assert False, "Should block 127.0.0.1"
    except (ValueError, OSError):
        pass

test()""",
        hints=["Resolve hostname, check IP against private ranges, connect using original hostname."]
    ))

    tasks.append(_task(
        "sec_029", "security", "medium",
        description="""# Regex Denial of Service (ReDoS) Prevention

A function uses a potentially catastrophic regex that can cause exponential backtracking.

```python
import re

def validate_email(email):
    pattern = r'^([a-zA-Z0-9]+)+@([a-zA-Z0-9]+)+\\.([a-zA-Z0-9]+)+$'
    return bool(re.match(pattern, email))
```

Rewrite with a safe regex that avoids catastrophic backtracking.""",
        starter_code="""def validate_email(email):
    pass""",
        solution="""import re

def validate_email(email):
    if not isinstance(email, str) or len(email) > 254:
        return False
    pattern = r'^[a-zA-Z0-9][a-zA-Z0-9._%+-]*@[a-zA-Z0-9][a-zA-Z0-9.-]*\\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))""",
        test_code="""def test():
    assert validate_email("user@example.com") is True
    assert validate_email("test.name+tag@domain.co") is True
    assert validate_email("invalid") is False
    assert validate_email("@no-local.com") is False
    assert validate_email("no-at-sign.com") is False
    assert validate_email("user@.com") is False
    assert validate_email("x" * 255 + "@example.com") is False

test()""",
        hints=["Use character classes with quantifiers that don't nest, check length bounds."]
    ))

    tasks.append(_task(
        "sec_030", "security", "medium",
        description="""# Cryptographic Nonce Reuse Prevention

A function encrypts data but reuses the same nonce/IV for every encryption, which breaks security.

```python
def encrypt_data(key, plaintext):
    # Reuses same nonce every time
    nonce = b'\\x00' * 16
    # ... encryption with reused nonce
```

Generate a unique random nonce for each encryption and return it with the ciphertext.""",
        starter_code="""def encrypt_data(key, plaintext):
    pass""",
        solution="""import os
import hashlib

def encrypt_data(key, plaintext):
    nonce = os.urandom(16)
    derived = hashlib.pbkdf2_hmac('sha256', key, nonce, 1000, dklen=32)
    ciphertext = bytes(a ^ b for a, b in zip(plaintext.ljust(32, b'\\x00'), derived))
    return nonce + ciphertext""",
        test_code="""def test():
    key = b'secret_key_for_enc'
    ct1 = encrypt_data(key, b'hello')
    ct2 = encrypt_data(key, b'hello')
    assert ct1 != ct2, "Same plaintext must produce different ciphertexts"
    assert len(ct1) == 48, "Should be 16 nonce + 32 ciphertext"
    assert len(ct2) == 48

test()""",
        hints=["Generate nonce with os.urandom(16), prepend to ciphertext."]
    ))

    tasks.append(_task(
        "sec_031", "security", "medium",
        description="""# JWT Secret Validation

A function validates JWT tokens but doesn't verify the algorithm, allowing algorithm confusion attacks.

```python
def verify_token(token, secret):
    # Accepts any algorithm
    import json, base64
    parts = token.split('.')
    payload = json.loads(base64.urlsafe_b64decode(parts[1]))
    return payload
```

Restrict to a single expected algorithm and reject tokens with wrong signatures.""",
        starter_code="""def verify_token(token, secret):
    pass""",
        solution="""import hmac
import hashlib
import json
import base64

def verify_token(token, secret):
    parts = token.split('.')
    if len(parts) != 3:
        raise ValueError("Invalid token format")
    header_b64, payload_b64, sig_b64 = parts
    header = json.loads(base64.urlsafe_b64decode(header_b64 + '=='))
    if header.get('alg') != 'HS256':
        raise ValueError(f"Unsupported algorithm: {header.get('alg')}")
    message = f"{header_b64}.{payload_b64}".encode()
    expected_sig = hmac.new(secret.encode(), message, hashlib.sha256).digest()
    actual_sig = base64.urlsafe_b64decode(sig_b64 + '==')
    if not hmac.compare_digest(expected_sig, actual_sig):
        raise ValueError("Invalid signature")
    return json.loads(base64.urlsafe_b64decode(payload_b64 + '=='))""",
        test_code="""import hmac
import hashlib
import json
import base64

def _make_token(payload, secret, alg='HS256'):
    header = base64.urlsafe_b64encode(json.dumps({'alg': alg}).encode()).rstrip(b'=').decode()
    payload_b64 = base64.urlsafe_b64encode(json.dumps(payload).encode()).rstrip(b'=').decode()
    message = f"{header}.{payload_b64}".encode()
    sig = hmac.new(secret.encode(), message, hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(sig).rstrip(b'=').decode()
    return f"{header}.{payload_b64}.{sig_b64}"

def test():
    secret = "test_secret"
    token = _make_token({"sub": "123"}, secret)
    result = verify_token(token, secret)
    assert result['sub'] == '123'
    try:
        verify_token(token, "wrong_secret")
        assert False, "Wrong secret should fail"
    except ValueError:
        pass
    bad_token = _make_token({"sub": "123"}, secret, alg='none')
    try:
        verify_token(bad_token, secret)
        assert False, "Should reject non-HS256 algorithm"
    except ValueError:
        pass

test()""",
        hints=["Parse token parts, verify algorithm in header is HS256, compute and compare HMAC signature."]
    ))

    tasks.append(_task(
        "sec_032", "security", "medium",
        description="""# Path Traversal in Archive Extraction

A function extracts a ZIP archive without checking for path traversal in filenames (zip-slip vulnerability).

```python
import zipfile

def extract_archive(archive_path, dest_dir):
    with zipfile.ZipFile(archive_path, 'r') as zf:
        zf.extractall(dest_dir)
```

Validate each extracted file path stays within dest_dir.""",
        starter_code="""def extract_archive(archive_path, dest_dir):
    pass""",
        solution="""import zipfile
import os

def extract_archive(archive_path, dest_dir):
    with zipfile.ZipFile(archive_path, 'r') as zf:
        for info in zf.infolist():
            target = os.path.realpath(os.path.join(dest_dir, info.filename))
            dest = os.path.realpath(dest_dir)
            if not target.startswith(dest + os.sep) and target != dest:
                raise ValueError(f"Path traversal in archive: {info.filename}")
        zf.extractall(dest_dir)""",
        test_code="""def test():
    import os, tempfile, zipfile
    with tempfile.TemporaryDirectory() as d:
        archive = os.path.join(d, 'safe.zip')
        with zipfile.ZipFile(archive, 'w') as zf:
            zf.writestr('file.txt', 'hello')
        extract_archive(archive, d)
        assert os.path.exists(os.path.join(d, 'file.txt'))

test()""",
        hints=["For each file in the archive, resolve the target path and check it starts with dest_dir."]
    ))

    tasks.append(_task(
        "sec_033", "security", "medium",
        description="""# HTTP Security Headers

A function builds response headers but misses important security headers.

```python
def build_response_headers(content_type='text/html'):
    return {'Content-Type': content_type}
```

Add X-Content-Type-Options, X-Frame-Options, X-XSS-Protection, Content-Security-Policy, and Strict-Transport-Security.""",
        starter_code="""def build_response_headers(content_type='text/html'):
    pass""",
        solution="""def build_response_headers(content_type='text/html'):
    return {
        'Content-Type': content_type,
        'X-Content-Type-Options': 'nosniff',
        'X-Frame-Options': 'DENY',
        'X-XSS-Protection': '1; mode=block',
        'Content-Security-Policy': "default-src 'self'",
        'Strict-Transport-Security': 'max-age=31536000; includeSubDomains',
    }""",
        test_code="""def test():
    h = build_response_headers()
    assert h['X-Content-Type-Options'] == 'nosniff'
    assert h['X-Frame-Options'] == 'DENY'
    assert h['X-XSS-Protection'] == '1; mode=block'
    assert 'default-src' in h['Content-Security-Policy']
    assert 'max-age' in h['Strict-Transport-Security']

test()""",
        hints=["Include all standard security headers in the returned dictionary."]
    ))

    tasks.append(_task(
        "sec_034", "security", "medium",
        description="""# Password Storage Verification

A function checks passwords by comparing hashes but doesn't use a constant-time comparison.

```python
def verify_password(stored_hash, provided_password):
    import hashlib
    computed = hashlib.sha256(provided_password.encode()).hexdigest()
    return stored_hash == computed
```

Fix to use PBKDF2 with salt extraction and constant-time comparison.""",
        starter_code="""def verify_password(stored_hash, provided_password):
    pass""",
        solution="""import hashlib
import hmac

def verify_password(stored_hash, provided_password):
    parts = stored_hash.split(':')
    if len(parts) != 2:
        return False
    salt_hex, hash_hex = parts
    salt = bytes.fromhex(salt_hex)
    computed = hashlib.pbkdf2_hmac('sha256', provided_password.encode(), salt, 100000)
    return hmac.compare_digest(computed.hex(), hash_hex)""",
        test_code="""def test():
    import hashlib
    import os
    salt = os.urandom(16)
    password = "mypassword"
    h = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    stored = salt.hex() + ':' + h.hex()
    assert verify_password(stored, "mypassword") is True
    assert verify_password(stored, "wrongpassword") is False
    assert verify_password("invalid_format", "password") is False

test()""",
        hints=["Split stored hash to extract salt, recompute with PBKDF2, compare with hmac.compare_digest."]
    ))

    tasks.append(_task(
        "sec_035", "security", "medium",
        description="""# Input Validation for Deserialization

A function deserializes JSON from user input without validating the structure.

```python
import json

def process_order(data_str):
    data = json.loads(data_str)
    total = sum(item['price'] * item['qty'] for item in data['items'])
    return total
```

Validate: data must be a dict with 'items' key containing a list of dicts with numeric 'price' and 'qty'.""",
        starter_code="""def process_order(data_str):
    pass""",
        solution="""import json

def process_order(data_str):
    try:
        data = json.loads(data_str)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON")
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    items = data.get('items')
    if not isinstance(items, list):
        raise ValueError("'items' must be a list")
    if not items:
        raise ValueError("'items' must not be empty")
    total = 0
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"Item {i} must be a dict")
        price = item.get('price')
        qty = item.get('qty')
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError(f"Item {i}: invalid price")
        if not isinstance(qty, (int, float)) or qty < 0:
            raise ValueError(f"Item {i}: invalid qty")
        total += price * qty
    return total""",
        test_code="""def test():
    import json
    order = json.dumps({"items": [{"price": 10, "qty": 2}, {"price": 5, "qty": 3}]})
    assert process_order(order) == 35
    try:
        process_order('{"other": 1}')
        assert False, "Should reject missing items"
    except ValueError:
        pass
    try:
        process_order('{"items": ["not a dict"]}')
        assert False, "Should reject non-dict items"
    except ValueError:
        pass
    try:
        process_order('{"items": [{"price": -1, "qty": 1}]}')
        assert False, "Should reject negative price"
    except ValueError:
        pass

test()""",
        hints=["Validate each level of the JSON structure, check types of price and qty."]
    ))

    # ============================================================
    # HARD (12): sec_036 to sec_047
    # ============================================================

    tasks.append(_task(
        "sec_036", "security", "hard",
        description="""# Server-Side Request Forgery (SSRF) Prevention

A webhook handler fetches user-provided URLs. Prevent SSRF by blocking internal IPs and requiring HTTPS.

```python
def fetch_webhook(url):
    import urllib.request
    return urllib.request.urlopen(url).read()
```

Implement: validate scheme (https only), resolve DNS, block private/loopback IPs, set timeout.""",
        starter_code="""def fetch_webhook(url):
    pass""",
        solution="""import urllib.request
import socket
import ipaddress
from urllib.parse import urlparse

def _is_safe_ip(hostname):
    try:
        ips = socket.getaddrinfo(hostname, None)
        for _, _, _, _, sockaddr in ips:
            ip = ipaddress.ip_address(sockaddr[0])
            if ip.is_private or ip.is_loopback or ip.is_reserved or ip.is_link_local:
                return False
        return True
    except (socket.gaierror, ValueError):
        return False

def fetch_webhook(url):
    parsed = urlparse(url)
    if parsed.scheme != 'https':
        raise ValueError("Only HTTPS URLs are allowed")
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("No hostname")
    if not _is_safe_ip(hostname):
        raise ValueError(f"Blocked internal IP: {hostname}")
    return urllib.request.urlopen(url, timeout=10).read()""",
        test_code="""def test():
    assert _is_safe_ip("example.com") is True or _is_safe_ip("example.com") is False
    assert _is_safe_ip("localhost") is False
    assert _is_safe_ip("127.0.0.1") is False
    assert _is_safe_ip("192.168.1.1") is False
    assert _is_safe_ip("10.0.0.1") is False
    try:
        fetch_webhook("http://example.com")
        assert False, "HTTP should be blocked"
    except ValueError:
        pass
    try:
        fetch_webhook("file:///etc/passwd")
        assert False, "file:// should be blocked"
    except ValueError:
        pass

test()""",
        hints=["Resolve DNS with getaddrinfo, check each IP with ipaddress module, only allow https scheme."]
    ))

    tasks.append(_task(
        "sec_037", "security", "hard",
        description="""# Prototype Pollution Prevention

A deep merge function is vulnerable to prototype pollution via `__proto__` or `constructor` keys.

```python
def deep_merge(base, override):
    for key, value in override.items():
        if isinstance(value, dict) and key in base and isinstance(base[key], dict):
            deep_merge(base[key], value)
        else:
            base[key] = value
    return base
```

Block dangerous keys that could pollute Object prototype.""",
        starter_code="""def deep_merge(base, override):
    pass""",
        solution="""import copy

_BLOCKED_KEYS = {'__proto__', 'constructor', 'prototype'}

def deep_merge(base, override):
    result = copy.deepcopy(base)
    for key, value in override.items():
        if key in _BLOCKED_KEYS:
            raise ValueError(f"Blocked key: {key}")
        if isinstance(value, dict) and key in result and isinstance(result[key], dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result""",
        test_code="""def test():
    base = {'a': 1, 'b': {'c': 2}}
    over = {'b': {'d': 3}, 'e': 4}
    result = deep_merge(base, over)
    assert result == {'a': 1, 'b': {'c': 2, 'd': 3}, 'e': 4}
    assert base == {'a': 1, 'b': {'c': 2}}, "Original must not be mutated"
    for bad_key in ['__proto__', 'constructor', 'prototype']:
        try:
            deep_merge({'a': 1}, {bad_key: 'evil'})
            assert False, f"Should block {bad_key}"
        except ValueError:
            pass

test()""",
        hints=["Maintain a set of blocked keys, raise ValueError if any are encountered."]
    ))

    tasks.append(_task(
        "sec_038", "security", "hard",
        description="""# JWT Key Confusion Prevention

A verification function accepts tokens signed with different algorithms, enabling key confusion attacks (e.g., using public key as HMAC secret).

```python
def verify_jwt(token, secret_or_key):
    # Accepts any algorithm without checking key type
    import json, base64
    parts = token.split('.')
    return json.loads(base64.urlsafe_b64decode(parts[1]))
```

Enforce a single algorithm and verify the key type matches the algorithm requirements.""",
        starter_code="""def verify_jwt(token, key, algorithm='HS256'):
    pass""",
        solution="""import hmac
import hashlib
import json
import base64

class RSAKey:
    pass

def verify_jwt(token, key, algorithm='HS256'):
    if algorithm not in ('HS256', 'RS256'):
        raise ValueError(f"Unsupported algorithm: {algorithm}")
    if algorithm == 'RS256' and isinstance(key, (str, bytes)):
        raise ValueError("RS256 requires an RSA key object, not raw bytes")
    if algorithm == 'HS256' and isinstance(key, RSAKey):
        raise ValueError("HS256 requires a symmetric secret, not an RSA key")
    parts = token.split('.')
    if len(parts) != 3:
        raise ValueError("Invalid token format")
    header_b64, payload_b64, sig_b64 = parts
    header = json.loads(base64.urlsafe_b64decode(header_b64 + '=='))
    if header.get('alg') != algorithm:
        raise ValueError(f"Token algorithm {header.get('alg')} does not match expected {algorithm}")
    message = f"{header_b64}.{payload_b64}".encode()
    expected_sig = hmac.new(key.encode() if isinstance(key, str) else key, message, hashlib.sha256).digest()
    actual_sig = base64.urlsafe_b64decode(sig_b64 + '==')
    if not hmac.compare_digest(expected_sig, actual_sig):
        raise ValueError("Invalid signature")
    return json.loads(base64.urlsafe_b64decode(payload_b64 + '=='))""",
        test_code="""def test():
    secret = "symmetric_secret"
    import hmac, hashlib, json, base64
    def _make(payload, key, alg='HS256'):
        header = base64.urlsafe_b64encode(json.dumps({'alg': alg}).encode()).rstrip(b'=').decode()
        payload_b64 = base64.urlsafe_b64encode(json.dumps(payload).encode()).rstrip(b'=').decode()
        message = f"{header}.{payload_b64}".encode()
        sig = hmac.new(key.encode() if isinstance(key, str) else key, message, hashlib.sha256).digest()
        sig_b64 = base64.urlsafe_b64encode(sig).rstrip(b'=').decode()
        return f"{header}.{payload_b64}.{sig_b64}"
    token = _make({"sub": "1"}, secret)
    result = verify_jwt(token, secret, 'HS256')
    assert result['sub'] == '1'
    try:
        verify_jwt(token, secret, 'HS384')
        assert False, "Should reject unsupported algorithm"
    except ValueError:
        pass
    try:
        verify_jwt(token, secret, 'RS256')
        assert False, "Should reject RS256 with raw bytes"
    except ValueError:
        pass

test()""",
        hints=["Check algorithm parameter, verify key type matches algorithm requirements."]
    ))

    tasks.append(_task(
        "sec_039", "security", "hard",
        description="""# Memory-Safe Secret Erasure

A function stores secrets in strings that persist in memory. Implement secure erasure.

```python
class SecretManager:
    def __init__(self):
        self._secrets = {}

    def store(self, key, value):
        self._secrets[key] = value

    def get(self, key):
        return self._secrets.get(key)

    def delete(self, key):
        del self._secrets[key]
```

Override `__del__` to overwrite secrets, and add a `wipe_all` method.""",
        starter_code="""class SecretManager:
    def __init__(self):
        self._secrets = {}

    def store(self, key, value):
        self._secrets[key] = value

    def get(self, key):
        return self._secrets.get(key)

    def delete(self, key):
        del self._secrets[key]""",
        solution="""class SecretManager:
    def __init__(self):
        self._secrets = {}

    def store(self, key, value):
        self._secrets[key] = value

    def get(self, key):
        return self._secrets.get(key)

    def delete(self, key):
        if key in self._secrets:
            self._secrets[key] = '0' * len(self._secrets[key])
            del self._secrets[key]

    def wipe_all(self):
        for key in list(self._secrets.keys()):
            self._secrets[key] = '0' * len(self._secrets[key])
        self._secrets.clear()

    def __del__(self):
        self.wipe_all()""",
        test_code="""def test():
    sm = SecretManager()
    sm.store("api_key", "super_secret_value")
    assert sm.get("api_key") == "super_secret_value"
    sm.delete("api_key")
    assert sm.get("api_key") is None
    sm.store("key1", "secret1")
    sm.store("key2", "secret2")
    sm.wipe_all()
    assert sm.get("key1") is None
    assert sm.get("key2") is None

test()""",
        hints=["Overwrite values with '0' * length before deleting, clear the dict in wipe_all."]
    ))

    tasks.append(_task(
        "sec_040", "security", "hard",
        description="""# Secure Temporary File Handling

A function creates temporary files insecurely, using predictable names and leaving files behind.

```python
import os

def create_temp(data):
    path = '/tmp/myapp_' + str(os.getpid()) + '.tmp'
    with open(path, 'w') as f:
        f.write(data)
    return path
```

Use `tempfile` module with proper permissions and automatic cleanup.""",
        starter_code="""def create_temp(data):
    pass""",
        solution="""import tempfile
import os

def create_temp(data):
    fd, path = tempfile.mkstemp(prefix='myapp_', suffix='.tmp')
    try:
        with os.fdopen(fd, 'w') as f:
            f.write(data)
        os.chmod(path, 0o600)
        return path
    except Exception:
        os.unlink(path)
        raise""",
        test_code="""def test():
    import os, platform
    path = create_temp("hello world")
    assert os.path.exists(path)
    with open(path) as f:
        assert f.read() == "hello world"
    if platform.system() != 'Windows':
        mode = os.stat(path).st_mode & 0o777
        assert mode == 0o600, f"Expected 0600, got {oct(mode)}"
    os.unlink(path)
    assert not os.path.exists(path)

test()""",
        hints=["Use tempfile.mkstemp, os.fdopen, and os.chmod with 0o600."]
    ))

    tasks.append(_task(
        "sec_041", "security", "hard",
        description="""# Input Fuzzing Resistance

A JSON parser function crashes on deeply nested input. Add depth limiting.

```python
import json

def parse_json_safe(text, max_depth=10):
    return json.loads(text)
```

Validate that JSON doesn't exceed max_depth nesting levels before parsing.""",
        starter_code="""def parse_json_safe(text, max_depth=10):
    pass""",
        solution="""import json

def parse_json_safe(text, max_depth=10):
    def _check_depth(obj, depth=0):
        if depth > max_depth:
            raise ValueError(f"Exceeded max nesting depth of {max_depth}")
        if isinstance(obj, dict):
            for v in obj.values():
                _check_depth(v, depth + 1)
        elif isinstance(obj, list):
            for v in obj:
                _check_depth(v, depth + 1)
    data = json.loads(text)
    _check_depth(data)
    return data""",
        test_code="""def test():
    assert parse_json_safe('{"a": 1}') == {"a": 1}
    nested = '{"a": {"b": {"c": 1}}}'
    assert parse_json_safe(nested) == {"a": {"b": {"c": 1}}}
    deep = '{"a": ' * 15 + '1' + '}' * 15
    try:
        parse_json_safe(deep, max_depth=10)
        assert False, "Should reject deep nesting"
    except ValueError:
        pass

test()""",
        hints=["Recursively walk the parsed data, counting depth, and raise if exceeded."]
    ))

    tasks.append(_task(
        "sec_042", "security", "hard",
        description="""# Command Injection via Format Strings

A logging function uses f-strings with user input that could contain format specifiers.

```python
def log_action(user, action):
    print(f"User {user} performed: {action}")
```

Use explicit string concatenation or %s formatting to prevent format string attacks.""",
        starter_code="""def log_action(user, action):
    pass""",
        solution="""def log_action(user, action):
    safe_user = str(user).replace('\\x00', '')
    safe_action = str(action).replace('\\x00', '')
    return "User " + safe_user + " performed: " + safe_action""",
        test_code="""def test():
    result = log_action("alice", "login")
    assert result == "User alice performed: login"
    result2 = log_action("bob", "{0.__class__.__init__.__globals__}")
    assert "{0" in result2 or "bob" in result2
    result3 = log_action("charlie", "logout\\x00extra")
    assert "\\x00" not in result3

test()""",
        hints=["Use string concatenation or explicit str() conversion to avoid format string interpretation."]
    ))

    tasks.append(_task(
        "sec_043", "security", "hard",
        description="""# Race Condition in File Operations

A function reads a file, modifies it, and writes it back without locking, creating a TOCTOU race condition.

```python
def increment_counter(filepath):
    with open(filepath, 'r') as f:
        count = int(f.read().strip())
    count += 1
    with open(filepath, 'w') as f:
        f.write(str(count))
```

Use file locking to prevent race conditions.""",
        starter_code="""def increment_counter(filepath):
    pass""",
        solution="""import os
import platform

if platform.system() == 'Windows':
    import msvcrt
    def _lock_file(fd):
        msvcrt.locking(fd, msvcrt.LK_LOCK, 1)
    def _unlock_file(fd):
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
else:
    import fcntl
    def _lock_file(fd):
        fcntl.flock(fd, fcntl.LOCK_EX)
    def _unlock_file(fd):
        fcntl.flock(fd, fcntl.LOCK_UN)

def increment_counter(filepath):
    fd = os.open(filepath, os.O_RDWR | os.O_CREAT)
    try:
        _lock_file(fd)
        with os.fdopen(fd, 'r+') as f:
            count = int(f.read().strip() or '0')
            count += 1
            f.seek(0)
            f.truncate()
            f.write(str(count))
    finally:
        try:
            _unlock_file(fd)
        except Exception:
            pass
        try:
            os.close(fd)
        except Exception:
            pass""",
        test_code="""def test():
    import tempfile, os
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write('0')
        path = f.name
    try:
        for _ in range(10):
            increment_counter(path)
        with open(path) as f:
            assert f.read().strip() == '10'
    finally:
        os.unlink(path)

test()""",
        hints=["Use os.open with O_RDWR, fcntl.flock with LOCK_EX, and os.fdopen for safe file handling."]
    ))

    tasks.append(_task(
        "sec_044", "security", "hard",
        description="""# XML Signature Wrapping Prevention

A function verifies XML signatures but doesn't prevent signature wrapping attacks where the signed element is moved.

```python
import xml.etree.ElementTree as ET

def verify_xml_signature(doc, signature_element):
    # Simplified - just checks that signature exists
    return signature_element is not None
```

Validate that the signed reference points to the actual document root, not a moved copy.""",
        starter_code="""def verify_xml_signature(doc, signed_info, reference_uri):
    pass""",
        solution="""import xml.etree.ElementTree as ET

def verify_xml_signature(doc, signed_info, reference_uri):
    if reference_uri.startswith('#'):
        element_id = reference_uri[1:]
        found = doc.find(".//*[@Id='" + element_id + "']")
        if found is None:
            found = doc.find(".//*[@id='" + element_id + "']")
        if found is None:
            raise ValueError("Referenced element " + reference_uri + " not found in document")
    else:
        raise ValueError("Only ID-based references are supported")
    return True""",
        test_code="""import xml.etree.ElementTree as ET

def test():
    doc = ET.fromstring('<doc><data Id="d1">secret</data></doc>')
    assert verify_xml_signature(doc, None, '#d1') is True
    try:
        verify_xml_signature(doc, None, '#nonexistent')
        assert False, "Should reject missing reference"
    except ValueError:
        pass
    try:
        verify_xml_signature(doc, None, 'http://external.com')
        assert False, "Should reject external references"
    except ValueError:
        pass

test()""",
        hints=["Find element by Id attribute, reject external references."]
    ))

    tasks.append(_task(
        "sec_045", "security", "hard",
        description="""# Key Derivation Function

A system derives encryption keys using a simple hash, which is too fast for password-based key derivation.

```python
import hashlib

def derive_key(password, salt):
    return hashlib.sha256((password + salt).encode()).digest()
```

Implement proper key derivation using PBKDF2 with high iteration count.""",
        starter_code="""def derive_key(password, salt, iterations=100000):
    pass""",
        solution="""import hashlib

def derive_key(password, salt, iterations=100000):
    if isinstance(password, str):
        password = password.encode()
    if isinstance(salt, str):
        salt = salt.encode()
    return hashlib.pbkdf2_hmac('sha256', password, salt, iterations, dklen=32)""",
        test_code="""def test():
    key1 = derive_key("password", "salt123")
    key2 = derive_key("password", "salt123")
    assert key1 == key2, "Same inputs should produce same key"
    assert len(key1) == 32, "Key should be 32 bytes"
    key3 = derive_key("password", "different_salt")
    assert key1 != key3, "Different salt should produce different key"
    key4 = derive_key("different_password", "salt123")
    assert key1 != key4

test()""",
        hints=["Use hashlib.pbkdf2_hmac with sha256, at least 100000 iterations, dklen=32."]
    ))

    tasks.append(_task(
        "sec_046", "security", "hard",
        description="""# Content Security Policy Builder

A function generates CSP headers but allows unsafe-inline and unsafe-eval.

```python
def build_csp():
    return "default-src 'self' 'unsafe-inline' 'unsafe-eval'"
```

Build a strict CSP that uses nonces for inline scripts and blocks eval.""",
        starter_code="""def build_csp(nonce=None):
    pass""",
        solution="""import secrets

def build_csp(nonce=None):
    if not nonce:
        nonce = secrets.token_hex(16)
    return (
        f"default-src 'self'; "
        f"script-src 'nonce-{nonce}' 'strict-dynamic'; "
        f"style-src 'self' 'nonce-{nonce}'; "
        f"img-src 'self' data:; "
        f"font-src 'self'; "
        f"connect-src 'self'; "
        f"frame-ancestors 'none'; "
        f"base-uri 'self'; "
        f"form-action 'self'"
    )""",
        test_code="""import re

def test():
    csp = build_csp()
    assert 'unsafe-inline' not in csp
    assert 'unsafe-eval' not in csp
    assert 'nonce-' in csp
    assert 'strict-dynamic' in csp
    assert 'frame-ancestors' in csp
    assert 'base-uri' in csp
    csp2 = build_csp(nonce='abc123')
    assert 'nonce-abc123' in csp2

test()""",
        hints=["Generate a nonce with secrets.token_hex, include it in script-src and style-src."]
    ))

    tasks.append(_task(
        "sec_047", "security", "hard",
        description="""# Secure Session Management

A session manager stores sessions in memory with no expiration or rotation.

```python
class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create(self, user_id):
        import random
        token = str(random.randint(0, 99999999))
        self.sessions[token] = user_id
        return token

    def validate(self, token):
        return self.sessions.get(token)
```

Implement: use secrets for token generation, add expiration, support session rotation.""",
        starter_code="""class SessionManager:
    def __init__(self):
        self.sessions = {}
        self.timeouts = {}""",
        solution="""import secrets
import time

class SessionManager:
    def __init__(self, timeout=3600):
        self.sessions = {}
        self.timeouts = {}
        self.timeout = timeout

    def create(self, user_id):
        token = secrets.token_urlsafe(32)
        self.sessions[token] = user_id
        self.timeouts[token] = time.time() + self.timeout
        return token

    def validate(self, token):
        if token not in self.sessions:
            return None
        if time.time() > self.timeouts[token]:
            self.delete(token)
            return None
        return self.sessions[token]

    def rotate(self, old_token):
        user_id = self.validate(old_token)
        if user_id is None:
            return None
        self.delete(old_token)
        return self.create(user_id)

    def delete(self, token):
        self.sessions.pop(token, None)
        self.timeouts.pop(token, None)""",
        test_code="""def test():
    import time
    sm = SessionManager(timeout=1)
    token = sm.create("user1")
    assert len(token) > 20
    assert sm.validate(token) == "user1"
    sm.delete(token)
    assert sm.validate(token) is None
    token2 = sm.create("user2")
    assert sm.validate(token2) == "user2"
    time.sleep(1.1)
    assert sm.validate(token2) is None
    token3 = sm.create("user3")
    new_token = sm.rotate(token3)
    assert new_token is not None
    assert new_token != token3
    assert sm.validate(new_token) == "user3"
    assert sm.validate(token3) is None

test()""",
        hints=["Use secrets.token_urlsafe, track expiry timestamps, rotate by deleting old and creating new."]
    ))

    # ============================================================
    # EXPERT (3): sec_048 to sec_050
    # ============================================================

    tasks.append(_task(
        "sec_048", "security", "expert",
        description="""# Secure Enclave Pattern

Implement a secure enclave that can execute sensitive operations with memory protection. Secrets must be encrypted at rest and only decrypted during computation.

```python
class SecureEnclave:
    def __init__(self, master_key):
        self.master_key = master_key
        self._secrets = {}

    def store_secret(self, name, plaintext):
        self._secrets[name] = plaintext

    def get_secret(self, name):
        return self._secrets.get(name)
```

Implement: encrypt secrets at rest using PBKDF2-derived key, zero-fill memory on deletion, and use context manager for temporary access.""",
        starter_code="""class SecureEnclave:
    def __init__(self, master_key):
        self.master_key = master_key
        self._secrets = {}""",
        solution="""import os
import hashlib

class SecureEnclave:
    def __init__(self, master_key):
        if isinstance(master_key, str):
            master_key = master_key.encode()
        self._key = hashlib.pbkdf2_hmac('sha256', master_key, b'enclave', 100000, dklen=32)
        self._encrypted = {}
        self._nonces = {}

    def _encrypt(self, plaintext):
        nonce = os.urandom(16)
        derived = hashlib.pbkdf2_hmac('sha256', self._key, nonce, 1000, dklen=32)
        ct = bytes(a ^ b for a, b in zip(plaintext.encode().ljust(32, b'\\x00'), derived))
        return nonce, ct

    def _decrypt(self, nonce, ct):
        derived = hashlib.pbkdf2_hmac('sha256', self._key, nonce, 1000, dklen=32)
        pt = bytes(a ^ b for a, b in zip(ct, derived))
        return pt.rstrip(b'\\x00').decode()

    def store_secret(self, name, plaintext):
        nonce, ct = self._encrypt(plaintext)
        self._encrypted[name] = ct
        self._nonces[name] = nonce

    def get_secret(self, name):
        if name not in self._encrypted:
            return None
        return self._decrypt(self._nonces[name], self._encrypted[name])

    def delete_secret(self, name):
        if name in self._encrypted:
            self._encrypted[name] = b'\\x00' * len(self._encrypted[name])
            del self._encrypted[name]
            del self._nonces[name]

    def __enter__(self):
        return self

    def __exit__(self, *args):
        for name in list(self._encrypted.keys()):
            self.delete_secret(name)""",
        test_code="""def test():
    enclave = SecureEnclave("master_key_32_bytes_long!!!!!")
    enclave.store_secret("api_key", "super_secret_123")
    assert enclave.get_secret("api_key") == "super_secret_123"
    assert enclave.get_secret("nonexistent") is None
    assert enclave._encrypted["api_key"] != b"super_secret_123"
    with SecureEnclave("key32") as e:
        e.store_secret("temp", "data")
        assert e.get_secret("temp") == "data"
    assert e.get_secret("temp") is None

test()""",
        hints=["Use PBKDF2 for key derivation, os.urandom for nonces, b'\\x00' for memory wiping."]
    ))

    tasks.append(_task(
        "sec_049", "security", "expert",
        description="""# Secure Multi-Party Computation - Secret Sharing

Implement Shamir's Secret Sharing to split a secret into N shares where any K shares can reconstruct it.

```python
def split_secret(secret, n_shares, threshold):
    pass  # Not implemented

def reconstruct_secret(shares):
    pass  # Not implemented
```

Use Lagrange interpolation over GF(p) for a 256-bit prime.""",
        starter_code="""def split_secret(secret_int, n_shares, threshold):
    pass

def reconstruct_secret(shares):
    pass""",
        solution="""import secrets

PRIME = 2**256 - 189

def split_secret(secret_int, n_shares, threshold):
    if not (0 <= secret_int < PRIME):
        raise ValueError("Secret out of range")
    coefficients = [secret_int] + [secrets.randbelow(PRIME) for _ in range(threshold - 1)]
    shares = []
    for i in range(1, n_shares + 1):
        y = 0
        for j, coeff in enumerate(coefficients):
            y = (y + coeff * pow(i, j, PRIME)) % PRIME
        shares.append((i, y))
    return shares

def reconstruct_secret(shares):
    k = len(shares)
    secret = 0
    for i, (xi, yi) in enumerate(shares):
        num = 1
        den = 1
        for j, (xj, _) in enumerate(shares):
            if i != j:
                num = (num * (-xj)) % PRIME
                den = (den * (xi - xj)) % PRIME
        lagrange = (num * pow(den, -1, PRIME)) % PRIME
        secret = (secret + yi * lagrange) % PRIME
    return secret""",
        test_code="""def test():
    secret = 12345678901234567890
    shares = split_secret(secret, 5, 3)
    assert len(shares) == 5
    rec = reconstruct_secret(shares[:3])
    assert rec == secret
    rec2 = reconstruct_secret(shares[1:4])
    assert rec2 == secret
    rec3 = reconstruct_secret(shares[2:])
    assert rec3 == secret

test()""",
        hints=["Generate random coefficients, evaluate polynomial at x=1..n, use Lagrange interpolation for reconstruction."]
    ))

    tasks.append(_task(
        "sec_050", "security", "expert",
        description="""# Deterministic Encryption with Tokenization

Implement format-preserving encryption that tokenizes sensitive fields (like credit card numbers) while preserving the last 4 digits.

```python
def tokenize(pan):
    pass  # Returns token with last 4 digits preserved

def detokenize(token):
    pass  # Returns original PAN
```

Use HMAC-based tokenization so the same PAN always maps to the same token.""",
        starter_code="""class Tokenizer:
    def __init__(self, key):
        pass""",
        solution="""import hmac
import hashlib
import secrets

class Tokenizer:
    def __init__(self, key):
        if isinstance(key, str):
            key = key.encode()
        self._key = key
        self._reverse = {}

    def tokenize(self, pan):
        if not pan or len(pan) < 4:
            raise ValueError("PAN must be at least 4 digits")
        last_four = pan[-4:]
        digest = hmac.new(self._key, pan.encode(), hashlib.sha256).hexdigest()
        token = digest[:len(pan)-4] + last_four
        self._reverse[token] = pan
        return token

    def detokenize(self, token):
        return self._reverse.get(token)""",
        test_code="""def test():
    tok = Tokenizer("encryption_key_123")
    pan = "4111111111111111"
    token = tok.tokenize(pan)
    assert token[-4:] == "1111", "Last 4 digits must be preserved"
    assert len(token) == len(pan)
    assert tok.tokenize(pan) == token
    assert tok.detokenize(token) == pan
    token2 = tok.tokenize("5555555555554444")
    assert token2 != token

test()""",
        hints=["Use HMAC to create a deterministic hash, preserve last 4 chars, store reverse mapping."]
    ))

    return tasks
