import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ── EASY (file_001 to file_012) ─────────────────────────────────────

    tasks.append(_task(
        tid="file_001",
        category="file_processing",
        difficulty="easy",
        description="Write a function that reads a text file and returns its contents as a string. Use tempfile for testing.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("Hello World")
        path = f.name
    try:
        result = read_text_file(path)
        assert result == "Hello World", f"Expected 'Hello World', got {result!r}"
    finally:
        os.unlink(path)
test()""",
        solution="""import tempfile, os
def read_text_file(path):
    with open(path, 'r') as f:
        return f.read()""",
        hints=["Use open() with 'r' mode to read text files"]
    ))

    tasks.append(_task(
        tid="file_002",
        category="file_processing",
        difficulty="easy",
        description="Write a function that writes a string to a text file. The function should create the file if it doesn't exist.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    path = os.path.join(tempfile.gettempdir(), 'test_write.txt')
    try:
        write_text_file(path, "test content")
        with open(path, 'r') as f:
            assert f.read() == "test content"
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import tempfile, os
def write_text_file(path, content):
    with open(path, 'w') as f:
        f.write(content)""",
        hints=["Use open() with 'w' mode to write text files"]
    ))

    tasks.append(_task(
        tid="file_003",
        category="file_processing",
        difficulty="easy",
        description="Write a function that uses pathlib to create a directory (including parent directories) if it doesn't exist.",
        starter_code="",
        test_code="""import tempfile, os
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    dir_path = os.path.join(base, "a", "b", "c")
    try:
        create_directory(dir_path)
        assert os.path.isdir(dir_path), f"Directory {dir_path} was not created"
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""from pathlib import Path
def create_directory(path):
    Path(path).mkdir(parents=True, exist_ok=True)""",
        hints=["Path.mkdir(parents=True, exist_ok=True) creates nested directories safely"]
    ))

    tasks.append(_task(
        tid="file_004",
        category="file_processing",
        difficulty="easy",
        description="Write a function that lists all .txt files in a directory using pathlib glob.",
        starter_code="",
        test_code="""import tempfile, os
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        for name in ["a.txt", "b.txt", "c.py", "d.txt"]:
            Path(base, name).write_text("x")
        result = list_txt_files(base)
        assert sorted(result) == ["a.txt", "b.txt", "d.txt"], f"Got {result}"
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""from pathlib import Path
def list_txt_files(directory):
    return [p.name for p in Path(directory).glob("*.txt")]""",
        hints=["Use Path.glob('*.txt') to find matching files"]
    ))

    tasks.append(_task(
        tid="file_005",
        category="file_processing",
        difficulty="easy",
        description="Write a function that reads a file and returns the number of lines it contains.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("line1\\nline2\\nline3\\n")
        path = f.name
    try:
        assert count_lines(path) == 3
    finally:
        os.unlink(path)
test()""",
        solution="""def count_lines(path):
    with open(path, 'r') as f:
        return sum(1 for _ in f)""",
        hints=["Iterate over the file object to count lines"]
    ))

    tasks.append(_task(
        tid="file_006",
        category="file_processing",
        difficulty="easy",
        description="Write a function that reads a file with a specific encoding (UTF-8) and returns its contents.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
        f.write("café résumé")
        path = f.name
    try:
        result = read_utf8_file(path)
        assert result == "café résumé", f"Got {result!r}"
    finally:
        os.unlink(path)
test()""",
        solution="""def read_utf8_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()""",
        hints=["Specify encoding='utf-8' when opening the file"]
    ))

    tasks.append(_task(
        tid="file_007",
        category="file_processing",
        difficulty="easy",
        description="Write a function that appends a line of text to an existing file.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("first line\\n")
        path = f.name
    try:
        append_line(path, "second line")
        with open(path, 'r') as f:
            content = f.read()
        assert content == "first line\\nsecond line\\n", f"Got {content!r}"
    finally:
        os.unlink(path)
test()""",
        solution="""def append_line(path, line):
    with open(path, 'a') as f:
        f.write(line + "\\n")""",
        hints=["Use open() with 'a' (append) mode"]
    ))

    tasks.append(_task(
        tid="file_008",
        category="file_processing",
        difficulty="easy",
        description="Write a function that uses pathlib to get the file size in bytes.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("hello")
        path = f.name
    try:
        size = get_file_size(path)
        assert size == 5, f"Expected 5, got {size}"
    finally:
        os.unlink(path)
test()""",
        solution="""from pathlib import Path
def get_file_size(path):
    return Path(path).stat().st_size""",
        hints=["Use Path.stat().st_size to get file size"]
    ))

    tasks.append(_task(
        tid="file_009",
        category="file_processing",
        difficulty="easy",
        description="Write a function that reads a CSV file and returns a list of rows (each row is a list of strings).",
        starter_code="",
        test_code="""import tempfile, os, csv
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["name", "age", "city"])
        writer.writerow(["Alice", "30", "NYC"])
        writer.writerow(["Bob", "25", "LA"])
        path = f.name
    try:
        rows = read_csv(path)
        assert rows == [["name", "age", "city"], ["Alice", "30", "NYC"], ["Bob", "25", "LA"]]
    finally:
        os.unlink(path)
test()""",
        solution="""import csv
def read_csv(path):
    with open(path, 'r', newline='') as f:
        reader = csv.reader(f)
        return [row for row in reader]""",
        hints=["Use csv.reader to parse CSV files"]
    ))

    tasks.append(_task(
        tid="file_010",
        category="file_processing",
        difficulty="easy",
        description="Write a function that writes a list of rows to a CSV file.",
        starter_code="",
        test_code="""import tempfile, os, csv
def test():
    path = os.path.join(tempfile.gettempdir(), 'test_write.csv')
    try:
        rows = [["name", "age"], ["Alice", "30"], ["Bob", "25"]]
        write_csv(path, rows)
        with open(path, 'r', newline='') as f:
            reader = csv.reader(f)
            result = [row for row in reader]
        assert result == rows
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import csv
def write_csv(path, rows):
    with open(path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(rows)""",
        hints=["Use csv.writer to write CSV files"]
    ))

    tasks.append(_task(
        tid="file_011",
        category="file_processing",
        difficulty="easy",
        description="Write a function that reads a JSON file and returns the parsed data.",
        starter_code="",
        test_code="""import tempfile, os, json
def test():
    data = {"name": "test", "values": [1, 2, 3]}
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(data, f)
        path = f.name
    try:
        result = read_json(path)
        assert result == data
    finally:
        os.unlink(path)
test()""",
        solution="""import json
def read_json(path):
    with open(path, 'r') as f:
        return json.load(f)""",
        hints=["Use json.load() to parse JSON files"]
    ))

    tasks.append(_task(
        tid="file_012",
        category="file_processing",
        difficulty="easy",
        description="Write a function that writes a dictionary to a JSON file with indentation for readability.",
        starter_code="",
        test_code="""import tempfile, os, json
def test():
    path = os.path.join(tempfile.gettempdir(), 'test_write.json')
    try:
        data = {"key": "value", "number": 42}
        write_json(path, data)
        with open(path, 'r') as f:
            content = f.read()
        assert "  " in content, "File should be indented"
        loaded = json.loads(content)
        assert loaded == data
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import json
def write_json(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)""",
        hints=["Use indent parameter in json.dump() for pretty printing"]
    ))

    # ── MEDIUM (file_013 to file_042) ───────────────────────────────────

    tasks.append(_task(
        tid="file_013",
        category="file_processing",
        difficulty="medium",
        description="Write a function that renames a file using pathlib. The function should return the new path.",
        starter_code="",
        test_code="""import tempfile, os
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    old = os.path.join(base, "old.txt")
    new = os.path.join(base, "new.txt")
    try:
        Path(old).write_text("content")
        result = rename_file(old, new)
        assert os.path.exists(new), "New file should exist"
        assert not os.path.exists(old), "Old file should not exist"
        assert Path(new).read_text() == "content"
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""from pathlib import Path
def rename_file(old_path, new_path):
    Path(old_path).rename(new_path)
    return new_path""",
        hints=["Path.rename() moves/renames a file"]
    ))

    tasks.append(_task(
        tid="file_014",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a CSV file using DictReader and returns a list of dictionaries.",
        starter_code="",
        test_code="""import tempfile, os, csv
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["name", "age", "city"])
        writer.writerow(["Alice", "30", "NYC"])
        writer.writerow(["Bob", "25", "LA"])
        path = f.name
    try:
        rows = read_csv_as_dicts(path)
        assert len(rows) == 2
        assert rows[0]["name"] == "Alice"
        assert rows[1]["city"] == "LA"
    finally:
        os.unlink(path)
test()""",
        solution="""import csv
def read_csv_as_dicts(path):
    with open(path, 'r', newline='') as f:
        reader = csv.DictReader(f)
        return [row for row in reader]""",
        hints=["csv.DictReader maps each row to a dictionary using the header row"]
    ))

    tasks.append(_task(
        tid="file_015",
        category="file_processing",
        difficulty="medium",
        description="Write a function that writes a list of dictionaries to a CSV file, using the dictionary keys as column headers.",
        starter_code="",
        test_code="""import tempfile, os, csv
def test():
    path = os.path.join(tempfile.gettempdir(), 'test_dicts.csv')
    try:
        data = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
        write_csv_from_dicts(path, data)
        with open(path, 'r', newline='') as f:
            reader = csv.DictReader(f)
            rows = [row for row in reader]
        assert len(rows) == 2
        assert rows[0]["name"] == "Alice"
        assert rows[1]["age"] == "25"
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import csv
def write_csv_from_dicts(path, data):
    if not data:
        return
    with open(path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)""",
        hints=["Use csv.DictWriter with writeheader() to write column names"]
    ))

    tasks.append(_task(
        tid="file_016",
        category="file_processing",
        difficulty="medium",
        description="Write a function that creates a ZIP archive from a list of files in a temporary directory. The function should return the path to the ZIP file.",
        starter_code="",
        test_code="""import tempfile, os, zipfile
def test():
    base = tempfile.mkdtemp()
    try:
        files = {}
        for name in ["a.txt", "b.txt", "c.txt"]:
            path = os.path.join(base, name)
            with open(path, 'w') as f:
                f.write(f"content of {name}")
            files[name] = path
        zip_path = os.path.join(base, "archive.zip")
        create_zip(zip_path, list(files.values()))
        assert os.path.exists(zip_path)
        with zipfile.ZipFile(zip_path, 'r') as zf:
            names = zf.namelist()
            assert len(names) == 3
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import zipfile
def create_zip(zip_path, file_paths):
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for path in file_paths:
            zf.write(path, os.path.basename(path))""",
        hints=["Use zipfile.ZipFile with 'w' mode to create archives"]
    ))

    tasks.append(_task(
        tid="file_017",
        category="file_processing",
        difficulty="medium",
        description="Write a function that extracts a ZIP archive to a specified directory.",
        starter_code="",
        test_code="""import tempfile, os, zipfile
def test():
    base = tempfile.mkdtemp()
    try:
        zip_path = os.path.join(base, "test.zip")
        with zipfile.ZipFile(zip_path, 'w') as zf:
            zf.writestr("file1.txt", "hello")
            zf.writestr("file2.txt", "world")
        extract_dir = os.path.join(base, "extracted")
        os.makedirs(extract_dir)
        extract_zip(zip_path, extract_dir)
        assert os.path.exists(os.path.join(extract_dir, "file1.txt"))
        assert os.path.exists(os.path.join(extract_dir, "file2.txt"))
        with open(os.path.join(extract_dir, "file1.txt")) as f:
            assert f.read() == "hello"
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import zipfile
def extract_zip(zip_path, extract_dir):
    with zipfile.ZipFile(zip_path, 'r') as zf:
        zf.extractall(extract_dir)""",
        hints=["Use ZipFile.extractall() to extract all files"]
    ))

    tasks.append(_task(
        tid="file_018",
        category="file_processing",
        difficulty="medium",
        description="Write a function that writes data to a JSON file with custom serialization for datetime objects. The function should accept a dict and serialize datetime objects as ISO format strings.",
        starter_code="",
        test_code="""import tempfile, os, json
from datetime import datetime
def test():
    path = os.path.join(tempfile.gettempdir(), 'test_custom.json')
    try:
        data = {"timestamp": datetime(2024, 1, 15, 10, 30, 0), "name": "test"}
        write_json_custom(path, data)
        with open(path, 'r') as f:
            raw = f.read()
        assert "2024-01-15T10:30:00" in raw
        loaded = json.loads(raw)
        assert loaded["name"] == "test"
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import json
from datetime import datetime
def json_serial(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")
def write_json_custom(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, default=json_serial, indent=2)""",
        hints=["Use the 'default' parameter of json.dump for custom serialization"]
    ))

    tasks.append(_task(
        tid="file_019",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a JSON file and deserializes ISO format datetime strings back to datetime objects.",
        starter_code="",
        test_code="""import tempfile, os, json
from datetime import datetime
def test():
    data = {"timestamp": "2024-01-15T10:30:00", "name": "test"}
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(data, f)
        path = f.name
    try:
        result = read_json_with_dates(path)
        assert isinstance(result["timestamp"], datetime)
        assert result["timestamp"] == datetime(2024, 1, 15, 10, 30, 0)
    finally:
        os.unlink(path)
test()""",
        solution="""import json
from datetime import datetime
def json_hook(obj):
    for key, value in obj.items():
        if isinstance(value, str):
            try:
                obj[key] = datetime.fromisoformat(value)
            except (ValueError, TypeError):
                pass
    return obj
def read_json_with_dates(path):
    with open(path, 'r') as f:
        return json.load(f, object_hook=json_hook)""",
        hints=["Use json.load with object_hook to deserialize custom types"]
    ))

    tasks.append(_task(
        tid="file_020",
        category="file_processing",
        difficulty="medium",
        description="Write a function that walks a directory tree and returns all file paths as a list of strings.",
        starter_code="",
        test_code="""import tempfile, os
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        for subdir in ["a", "a/b", "c"]:
            os.makedirs(os.path.join(base, subdir), exist_ok=True)
        for name in ["a/file1.txt", "a/b/file2.txt", "c/file3.txt"]:
            Path(base, name).write_text("x")
        result = walk_directory(base)
        assert len(result) == 3
        basenames = [os.path.basename(p) for p in result]
        assert "file1.txt" in basenames
        assert "file2.txt" in basenames
        assert "file3.txt" in basenames
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import os
def walk_directory(root):
    result = []
    for dirpath, dirnames, filenames in os.walk(root):
        for f in filenames:
            result.append(os.path.join(dirpath, f))
    return result""",
        hints=["os.walk() yields (dirpath, dirnames, filenames) for each directory"]
    ))

    tasks.append(_task(
        tid="file_021",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a text file and returns the number of words (separated by whitespace).",
        starter_code="",
        test_code="""import tempfile
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("hello world foo bar")
        path = f.name
    try:
        assert count_words(path) == 4
    finally:
        import os
        os.unlink(path)
test()""",
        solution="""def count_words(path):
    with open(path, 'r') as f:
        content = f.read()
    return len(content.split())""",
        hints=["str.split() with no arguments splits on any whitespace"]
    ))

    tasks.append(_task(
        tid="file_022",
        category="file_processing",
        difficulty="medium",
        description="Write a function that compresses a string using gzip and writes it to a file. Then write a corresponding decompress function.",
        starter_code="",
        test_code="""import tempfile, os, gzip
def test():
    path = os.path.join(tempfile.gettempdir(), 'test.gz')
    try:
        compress_gzip(path, "hello gzip world " * 100)
        assert os.path.exists(path)
        result = decompress_gzip(path)
        assert result == "hello gzip world " * 100
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import gzip
def compress_gzip(path, data):
    with gzip.open(path, 'wt', encoding='utf-8') as f:
        f.write(data)
def decompress_gzip(path):
    with gzip.open(path, 'rt', encoding='utf-8') as f:
        return f.read()""",
        hints=["Use gzip.open with 'wt' for writing text, 'rt' for reading"]
    ))

    tasks.append(_task(
        tid="file_023",
        category="file_processing",
        difficulty="medium",
        description="Write a function that creates a temporary directory, creates files inside it, and returns the directory path. The function should ensure cleanup.",
        starter_code="",
        test_code="""import os
from pathlib import Path
def test():
    temp_dir = create_temp_workspace(["data.csv", "config.json", "notes.txt"])
    try:
        assert os.path.isdir(temp_dir)
        for name in ["data.csv", "config.json", "notes.txt"]:
            assert Path(temp_dir, name).exists(), f"{name} not found"
    finally:
        import shutil
        shutil.rmtree(temp_dir)
test()""",
        solution="""import tempfile, os
from pathlib import Path
def create_temp_workspace(filenames):
    temp_dir = tempfile.mkdtemp()
    for name in filenames:
        Path(temp_dir, name).write_text("")
    return temp_dir""",
        hints=["tempfile.mkdtemp() creates a unique temporary directory"]
    ))

    tasks.append(_task(
        tid="file_024",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a file and replaces all occurrences of a substring with another string, writing the result back.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("hello world, hello python")
        path = f.name
    try:
        replace_in_file(path, "hello", "hi")
        with open(path) as f:
            assert f.read() == "hi world, hi python"
    finally:
        os.unlink(path)
test()""",
        solution="""def replace_in_file(path, old, new):
    with open(path, 'r') as f:
        content = f.read()
    content = content.replace(old, new)
    with open(path, 'w') as f:
        f.write(content)""",
        hints=["Read the file, use str.replace(), then write it back"]
    ))

    tasks.append(_task(
        tid="file_025",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a CSV file, filters rows based on a column value, and writes the filtered rows to a new CSV file.",
        starter_code="",
        test_code="""import tempfile, os, csv
def test():
    src = os.path.join(tempfile.gettempdir(), 'src.csv')
    dst = os.path.join(tempfile.gettempdir(), 'dst.csv')
    try:
        with open(src, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["name", "age", "city"])
            writer.writerow(["Alice", "30", "NYC"])
            writer.writerow(["Bob", "25", "LA"])
            writer.writerow(["Charlie", "35", "NYC"])
        filter_csv(src, dst, "city", "NYC")
        with open(dst, 'r', newline='') as f:
            rows = list(csv.reader(f))
        assert len(rows) == 3  # header + 2 filtered
        assert rows[1][0] == "Alice"
        assert rows[2][0] == "Charlie"
    finally:
        os.unlink(src)
        if os.path.exists(dst):
            os.unlink(dst)
test()""",
        solution="""import csv
def filter_csv(src, dst, column, value):
    with open(src, 'r', newline='') as fin, open(dst, 'w', newline='') as fout:
        reader = csv.DictReader(fin)
        writer = csv.DictWriter(fout, fieldnames=reader.fieldnames)
        writer.writeheader()
        for row in reader:
            if row[column] == value:
                writer.writerow(row)""",
        hints=["Use csv.DictReader to access columns by name"]
    ))

    tasks.append(_task(
        tid="file_026",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a JSON file, applies a transformation to all string values (convert to uppercase), and writes it back.",
        starter_code="",
        test_code="""import tempfile, os, json
def test():
    data = {"greeting": "hello", "nested": {"msg": "world"}, "number": 42}
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(data, f)
        path = f.name
    try:
        transform_json_strings(path, str.upper)
        with open(path) as f:
            result = json.load(f)
        assert result == {"greeting": "HELLO", "nested": {"msg": "WORLD"}, "number": 42}
    finally:
        os.unlink(path)
test()""",
        solution="""import json
def transform_strings(obj, func):
    if isinstance(obj, dict):
        return {k: transform_strings(v, func) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [transform_strings(item, func) for item in obj]
    elif isinstance(obj, str):
        return func(obj)
    return obj
def transform_json_strings(path, func):
    with open(path, 'r') as f:
        data = json.load(f)
    data = transform_strings(data, func)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)""",
        hints=["Recursively traverse the JSON structure to transform values"]
    ))

    tasks.append(_task(
        tid="file_027",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a binary file and returns its content as bytes.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    data = bytes(range(256))
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(data)
        path = f.name
    try:
        result = read_binary(path)
        assert result == data
    finally:
        os.unlink(path)
test()""",
        solution="""def read_binary(path):
    with open(path, 'rb') as f:
        return f.read()""",
        hints=["Open the file with 'rb' mode for binary reading"]
    ))

    tasks.append(_task(
        tid="file_028",
        category="file_processing",
        difficulty="medium",
        description="Write a function that writes bytes to a binary file.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    data = bytes(range(256))
    path = os.path.join(tempfile.gettempdir(), 'test.bin')
    try:
        write_binary(path, data)
        with open(path, 'rb') as f:
            assert f.read() == data
    finally:
        os.unlink(path)
test()""",
        solution="""def write_binary(path, data):
    with open(path, 'wb') as f:
        f.write(data)""",
        hints=["Open the file with 'wb' mode for binary writing"]
    ))

    tasks.append(_task(
        tid="file_029",
        category="file_processing",
        difficulty="medium",
        description="Write a function that parses a simple INI-format config file (lines of key=value) and returns a dictionary.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    content = "host=localhost\\nport=8080\\nverbose=true\\n"
    with tempfile.NamedTemporaryFile(mode='w', suffix='.ini', delete=False) as f:
        f.write(content)
        path = f.name
    try:
        result = parse_ini(path)
        assert result == {"host": "localhost", "port": "8080", "verbose": "true"}
    finally:
        os.unlink(path)
test()""",
        solution="""def parse_ini(path):
    config = {}
    with open(path, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or line.startswith('['):
                continue
            if '=' in line:
                key, value = line.split('=', 1)
                config[key.strip()] = value.strip()
    return config""",
        hints=["Split each line on '=' and strip whitespace from key/value"]
    ))

    tasks.append(_task(
        tid="file_030",
        category="file_processing",
        difficulty="medium",
        description="Write a function that logs entries to a file. Each entry should have a timestamp and message. The function should append to the file.",
        starter_code="",
        test_code="""import tempfile, os
from datetime import datetime
def test():
    path = os.path.join(tempfile.gettempdir(), 'test.log')
    try:
        log_entry(path, "Server started")
        log_entry(path, "Request received")
        with open(path) as f:
            lines = f.readlines()
        assert len(lines) == 2
        assert "Server started" in lines[0]
        assert "Request received" in lines[1]
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""from datetime import datetime
def log_entry(path, message):
    timestamp = datetime.now().isoformat()
    with open(path, 'a') as f:
        f.write(f"{timestamp} - {message}\\n")""",
        hints=["Use datetime.now().isoformat() for timestamps"]
    ))

    tasks.append(_task(
        tid="file_031",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a log file and returns all entries matching a given keyword.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    content = "2024-01-15 INFO Server started\\n2024-01-15 ERROR Connection failed\\n2024-01-15 INFO Request received\\n"
    with tempfile.NamedTemporaryFile(mode='w', suffix='.log', delete=False) as f:
        f.write(content)
        path = f.name
    try:
        result = search_log(path, "ERROR")
        assert len(result) == 1
        assert "Connection failed" in result[0]
    finally:
        os.unlink(path)
test()""",
        solution="""def search_log(path, keyword):
    matches = []
    with open(path, 'r') as f:
        for line in f:
            if keyword in line:
                matches.append(line.strip())
    return matches""",
        hints=["Iterate through lines and check if keyword is in each line"]
    ))

    tasks.append(_task(
        tid="file_032",
        category="file_processing",
        difficulty="medium",
        description="Write a function that copies a file from one location to another using shutil.",
        starter_code="",
        test_code="""import tempfile, os, shutil
def test():
    base = tempfile.mkdtemp()
    try:
        src = os.path.join(base, "source.txt")
        dst = os.path.join(base, "dest.txt")
        with open(src, 'w') as f:
            f.write("copy me")
        copy_file(src, dst)
        assert os.path.exists(dst)
        with open(dst) as f:
            assert f.read() == "copy me"
    finally:
        shutil.rmtree(base)
test()""",
        solution="""import shutil
def copy_file(src, dst):
    shutil.copy2(src, dst)""",
        hints=["shutil.copy2 preserves file metadata"]
    ))

    tasks.append(_task(
        tid="file_033",
        category="file_processing",
        difficulty="medium",
        description="Write a function that deletes all files with a given extension from a directory.",
        starter_code="",
        test_code="""import tempfile, os
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        for name in ["a.txt", "b.py", "c.txt", "d.log"]:
            Path(base, name).write_text("x")
        delete_by_extension(base, ".txt")
        remaining = os.listdir(base)
        assert "a.txt" not in remaining
        assert "c.txt" not in remaining
        assert "b.py" in remaining
        assert "d.log" in remaining
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import os
from pathlib import Path
def delete_by_extension(directory, ext):
    for path in Path(directory).glob(f"*{ext}"):
        os.unlink(path)""",
        hints=["Use Path.glob() to find files by extension, then os.unlink()"]
    ))

    tasks.append(_task(
        tid="file_034",
        category="file_processing",
        difficulty="medium",
        description="Write a function that finds duplicate files in a directory by comparing their MD5 hashes.",
        starter_code="",
        test_code="""import tempfile, os, hashlib
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        content = "duplicate content"
        Path(base, "file1.txt").write_text(content)
        Path(base, "file2.txt").write_text(content)
        Path(base, "file3.txt").write_text("unique content")
        dupes = find_duplicates(base)
        assert len(dupes) >= 1
        for group in dupes:
            assert len(group) >= 2
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import hashlib, os
from pathlib import Path
def file_hash(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()
def find_duplicates(directory):
    hashes = {}
    for path in Path(directory).iterdir():
        if path.is_file():
            h = file_hash(path)
            hashes.setdefault(h, []).append(str(path))
    return [files for files in hashes.values() if len(files) > 1]""",
        hints=["Hash each file and group by hash value"]
    ))

    tasks.append(_task(
        tid="file_035",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a CSV file and returns a summary: row count, column names, and numeric column statistics (min, max, mean).",
        starter_code="",
        test_code="""import tempfile, os, csv
def test():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["name", "score", "grade"])
        writer.writerow(["Alice", "85", "A"])
        writer.writerow(["Bob", "92", "A"])
        writer.writerow(["Charlie", "78", "B"])
        path = f.name
    try:
        result = summarize_csv(path)
        assert result["row_count"] == 3
        assert result["columns"] == ["name", "score", "grade"]
        assert result["numeric_stats"]["score"]["min"] == 78
        assert result["numeric_stats"]["score"]["max"] == 92
        assert abs(result["numeric_stats"]["score"]["mean"] - 85.0) < 0.01
    finally:
        os.unlink(path)
test()""",
        solution="""import csv
def summarize_csv(path):
    with open(path, 'r', newline='') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    columns = list(rows[0].keys()) if rows else []
    numeric_stats = {}
    for col in columns:
        values = []
        for row in rows:
            try:
                values.append(float(row[col]))
            except (ValueError, KeyError):
                pass
        if values:
            numeric_stats[col] = {
                "min": min(values),
                "max": max(values),
                "mean": sum(values) / len(values)
            }
    return {
        "row_count": len(rows),
        "columns": columns,
        "numeric_stats": numeric_stats
    }""",
        hints=["Try to convert each column value to float to detect numeric columns"]
    ))

    tasks.append(_task(
        tid="file_036",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a file in chunks and returns the total number of bytes read.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    data = b"x" * 10000
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(data)
        path = f.name
    try:
        total = read_in_chunks(path, chunk_size=1024)
        assert total == 10000
    finally:
        os.unlink(path)
test()""",
        solution="""def read_in_chunks(path, chunk_size=8192):
    total = 0
    with open(path, 'rb') as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            total += len(chunk)
    return total""",
        hints=["Read file in fixed-size chunks until empty chunk is returned"]
    ))

    tasks.append(_task(
        tid="file_037",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a YAML file (using the yaml module) and returns the parsed data.",
        starter_code="",
        test_code="""import tempfile, os
import yaml
def test():
    data = {"database": {"host": "localhost", "port": 5432}, "debug": True}
    with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        yaml.dump(data, f)
        path = f.name
    try:
        result = read_yaml(path)
        assert result == data
    finally:
        os.unlink(path)
test()""",
        solution="""import yaml
def read_yaml(path):
    with open(path, 'r') as f:
        return yaml.safe_load(f)""",
        hints=["Use yaml.safe_load() for safe YAML parsing"]
    ))

    tasks.append(_task(
        tid="file_038",
        category="file_processing",
        difficulty="medium",
        description="Write a function that writes a dictionary to a YAML file.",
        starter_code="",
        test_code="""import tempfile, os
import yaml
def test():
    path = os.path.join(tempfile.gettempdir(), 'test.yaml')
    try:
        data = {"name": "test", "items": [1, 2, 3]}
        write_yaml(path, data)
        with open(path, 'r') as f:
            loaded = yaml.safe_load(f)
        assert loaded == data
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import yaml
def write_yaml(path, data):
    with open(path, 'w') as f:
        yaml.dump(data, f, default_flow_style=False)""",
        hints=["Use yaml.dump() to write YAML files"]
    ))

    tasks.append(_task(
        tid="file_039",
        category="file_processing",
        difficulty="medium",
        description="Write a function that creates a SQLite database with a table, inserts rows, and queries them back.",
        starter_code="",
        test_code="""import tempfile, os
import sqlite3
def test():
    path = os.path.join(tempfile.gettempdir(), 'test.db')
    try:
        create_and_query(path)
        conn = sqlite3.connect(path)
        cursor = conn.execute("SELECT * FROM users ORDER BY name")
        rows = cursor.fetchall()
        conn.close()
        assert len(rows) == 2
        assert rows[0] == (1, "Alice", 30)
        assert rows[1] == (2, "Bob", 25)
    finally:
        os.unlink(path)
test()""",
        solution="""import sqlite3
def create_and_query(path):
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
    conn.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Alice", 30))
    conn.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Bob", 25))
    conn.commit()
    conn.close()""",
        hints=["Use parameterized queries with ? placeholders"]
    ))

    tasks.append(_task(
        tid="file_040",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a JSON file, filters entries based on a condition, and writes the result to a new JSON file.",
        starter_code="",
        test_code="""import tempfile, os, json
def test():
    data = [
        {"name": "Alice", "age": 30},
        {"name": "Bob", "age": 25},
        {"name": "Charlie", "age": 35}
    ]
    src = os.path.join(tempfile.gettempdir(), 'src.json')
    dst = os.path.join(tempfile.gettempdir(), 'dst.json')
    try:
        with open(src, 'w') as f:
            json.dump(data, f)
        filter_json(src, dst, lambda x: x["age"] >= 30)
        with open(dst) as f:
            result = json.load(f)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["name"] == "Charlie"
    finally:
        os.unlink(src)
        if os.path.exists(dst):
            os.unlink(dst)
test()""",
        solution="""import json
def filter_json(src, dst, condition):
    with open(src, 'r') as f:
        data = json.load(f)
    filtered = [item for item in data if condition(item)]
    with open(dst, 'w') as f:
        json.dump(filtered, f, indent=2)""",
        hints=["Use a list comprehension with the condition function"]
    ))

    tasks.append(_task(
        tid="file_041",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a file and computes basic statistics: file size, line count, word count, and character count.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    content = "Hello World\\nPython is great\\n"
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(content)
        path = f.name
    try:
        stats = file_statistics(path)
        assert stats["size_bytes"] == os.path.getsize(path)
        assert stats["line_count"] == 2
        assert stats["word_count"] == 5
        assert stats["char_count"] == len(content)
    finally:
        os.unlink(path)
test()""",
        solution="""import os
def file_statistics(path):
    size = os.path.getsize(path)
    with open(path, 'r') as f:
        content = f.read()
    return {
        "size_bytes": size,
        "line_count": content.count('\\n'),
        "word_count": len(content.split()),
        "char_count": len(content)
    }""",
        hints=["Use os.path.getsize() for file size, str.split() for words"]
    ))

    tasks.append(_task(
        tid="file_042",
        category="file_processing",
        difficulty="medium",
        description="Write a function that reads a CSV file and converts it to a JSON file with an array of objects.",
        starter_code="",
        test_code="""import tempfile, os, csv, json
def test():
    csv_path = os.path.join(tempfile.gettempdir(), 'input.csv')
    json_path = os.path.join(tempfile.gettempdir(), 'output.json')
    try:
        with open(csv_path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["x", "y", "z"])
            writer.writerow(["1", "2", "3"])
            writer.writerow(["4", "5", "6"])
        csv_to_json(csv_path, json_path)
        with open(json_path) as f:
            data = json.load(f)
        assert data == [{"x": "1", "y": "2", "z": "3"}, {"x": "4", "y": "5", "z": "6"}]
    finally:
        os.unlink(csv_path)
        if os.path.exists(json_path):
            os.unlink(json_path)
test()""",
        solution="""import csv, json
def csv_to_json(csv_path, json_path):
    with open(csv_path, 'r', newline='') as f:
        reader = csv.DictReader(f)
        data = [row for row in reader]
    with open(json_path, 'w') as f:
        json.dump(data, f, indent=2)""",
        hints=["csv.DictReader automatically uses the first row as keys"]
    ))

    # ── HARD (file_043 to file_055) ─────────────────────────────────────

    tasks.append(_task(
        tid="file_043",
        category="file_processing",
        difficulty="hard",
        description="Write a function that implements a simple file locking mechanism using fcntl (Unix) or msvcrt (Windows). The function should acquire an exclusive lock on a file, perform an operation, and release the lock.",
        starter_code="",
        test_code="""import tempfile, os, sys, threading, time
def test():
    path = os.path.join(tempfile.gettempdir(), 'lock_test.txt')
    try:
        with open(path, 'w') as f:
            f.write("initial")
        results = []
        def writer(val):
            with file_lock(path):
                with open(path, 'r') as f:
                    current = f.read().strip()
                time.sleep(0.01)
                with open(path, 'w') as f:
                    f.write(val)
                results.append(val)
        t1 = threading.Thread(target=writer, args=("first",))
        t2 = threading.Thread(target=writer, args=("second",))
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        with open(path) as f:
            final = f.read().strip()
        assert final in ("first", "second"), f"Got {final}"
    finally:
        os.unlink(path)
test()""",
        solution="""import os, sys, threading

_file_locks = {}
_file_locks_lock = threading.Lock()

def file_lock(path):
    class FileLock:
        def __enter__(self):
            with _file_locks_lock:
                if path not in _file_locks:
                    _file_locks[path] = threading.Lock()
                self._lock = _file_locks[path]
            self._lock.acquire()
            return self
        def __exit__(self, *args):
            self._lock.release()
    return FileLock()""",
        hints=["Use threading.Lock for cross-platform file locking"]
    ))

    tasks.append(_task(
        tid="file_044",
        category="file_processing",
        difficulty="hard",
        description="Write a function that computes a directory tree size recursively, returning total size in bytes and file count.",
        starter_code="",
        test_code="""import tempfile, os
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        Path(base, "a.txt").write_text("hello")
        subdir = os.path.join(base, "sub")
        os.makedirs(subdir)
        Path(subdir, "b.txt").write_text("world!")
        Path(subdir, "c.txt").write_text("test")
        result = directory_size(base)
        assert result["file_count"] == 3
        assert result["total_bytes"] == len("hello") + len("world!") + len("test")
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import os
def directory_size(path):
    total_bytes = 0
    file_count = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            total_bytes += os.path.getsize(fp)
            file_count += 1
    return {"total_bytes": total_bytes, "file_count": file_count}""",
        hints=["os.walk() traverses all subdirectories recursively"]
    ))

    tasks.append(_task(
        tid="file_045",
        category="file_processing",
        difficulty="hard",
        description="Write a function that reads a large CSV file in chunks, processes each chunk, and aggregates results. Specifically, compute the sum and count of a numeric column across all chunks.",
        starter_code="",
        test_code="""import tempfile, os, csv
def test():
    path = os.path.join(tempfile.gettempdir(), 'large.csv')
    try:
        with open(path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["name", "value"])
            for i in range(1000):
                writer.writerow([f"item_{i}", str(i)])
        result = aggregate_csv(path, "value", chunk_size=200)
        assert result["count"] == 1000
        assert result["sum"] == sum(range(1000))
        assert result["mean"] == 499.5
    finally:
        os.unlink(path)
test()""",
        solution="""import csv
def aggregate_csv(path, column, chunk_size=1000):
    total_sum = 0
    total_count = 0
    with open(path, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            total_sum += float(row[column])
            total_count += 1
    return {
        "sum": total_sum,
        "count": total_count,
        "mean": total_sum / total_count if total_count > 0 else 0
    }""",
        hints=["Process rows one at a time to handle large files without loading all into memory"]
    ))

    tasks.append(_task(
        tid="file_046",
        category="file_processing",
        difficulty="hard",
        description="Write a function that performs a three-way merge of sorted files. Given three sorted text files, merge them into a single sorted output file.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    files = []
    for lines in [["1", "3", "5"], ["2", "4", "6"], ["0", "7", "8"]]:
        f = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
        f.write("\\n".join(lines) + "\\n")
        f.close()
        files.append(f.name)
    output = os.path.join(tempfile.gettempdir(), 'merged.txt')
    try:
        merge_sorted_files(files, output)
        with open(output) as f:
            result = [line.strip() for line in f if line.strip()]
        assert result == sorted(result, key=int)
        assert len(result) == 9
    finally:
        for p in files:
            os.unlink(p)
        if os.path.exists(output):
            os.unlink(output)
test()""",
        solution="""import heapq
def merge_sorted_files(input_paths, output_path):
    files = [open(p, 'r') for p in input_paths]
    with open(output_path, 'w') as out:
        for line in heapq.merge(*files):
            out.write(line)
    for f in files:
        f.close()""",
        hints=["heapq.merge() efficiently merges sorted iterables"]
    ))

    tasks.append(_task(
        tid="file_047",
        category="file_processing",
        difficulty="hard",
        description="Write a function that creates a tar.gz archive from a directory, preserving the directory structure.",
        starter_code="",
        test_code="""import tempfile, os, tarfile
def test():
    base = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(base, "subdir"))
        with open(os.path.join(base, "file1.txt"), 'w') as f:
            f.write("content1")
        with open(os.path.join(base, "subdir", "file2.txt"), 'w') as f:
            f.write("content2")
        archive = os.path.join(base, "archive.tar.gz")
        create_tar_gz(archive, base)
        assert os.path.exists(archive)
        with tarfile.open(archive, 'r:gz') as tar:
            names = tar.getnames()
            assert any("file1.txt" in n for n in names)
            assert any("file2.txt" in n for n in names)
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import tarfile, os
def create_tar_gz(archive_path, source_dir):
    with tarfile.open(archive_path, 'w:gz') as tar:
        tar.add(source_dir, arcname=os.path.basename(source_dir))""",
        hints=["Use tarfile.open with 'w:gz' mode for gzip-compressed tar"]
    ))

    tasks.append(_task(
        tid="file_048",
        category="file_processing",
        difficulty="hard",
        description="Write a function that performs file deduplication: given a directory, find all duplicate files by content hash and return a list of groups of duplicate file paths.",
        starter_code="",
        test_code="""import tempfile, os, hashlib
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        content_a = "same content"
        content_b = "different content"
        Path(base, "a1.txt").write_text(content_a)
        Path(base, "a2.txt").write_text(content_a)
        Path(base, "a3.txt").write_text(content_a)
        Path(base, "b1.txt").write_text(content_b)
        Path(base, "b2.txt").write_text(content_b)
        groups = deduplicate_files(base)
        assert len(groups) == 2
        sizes = sorted([len(g) for g in groups])
        assert sizes == [2, 3]
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import hashlib, os
from pathlib import Path
def content_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()
def deduplicate_files(directory):
    hash_map = {}
    for path in Path(directory).rglob('*'):
        if path.is_file():
            h = content_hash(str(path))
            hash_map.setdefault(h, []).append(str(path))
    return [group for group in hash_map.values() if len(group) > 1]""",
        hints=["Hash file contents and group by hash value"]
    ))

    tasks.append(_task(
        tid="file_049",
        category="file_processing",
        difficulty="hard",
        description="Write a function that reads a SQLite database, performs a complex query with aggregation, and returns structured results. Create a table of orders, insert sample data, and compute total revenue per customer.",
        starter_code="",
        test_code="""import tempfile, os, sqlite3
def test():
    path = os.path.join(tempfile.gettempdir(), 'orders.db')
    try:
        conn = sqlite3.connect(path)
        conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT, amount REAL)")
        for customer, amount in [("Alice", 100), ("Bob", 200), ("Alice", 50), ("Bob", 150), ("Charlie", 300)]:
            conn.execute("INSERT INTO orders (customer, amount) VALUES (?, ?)", (customer, amount))
        conn.commit()
        conn.close()
        result = revenue_by_customer(path)
        assert result["Alice"] == 150.0
        assert result["Bob"] == 350.0
        assert result["Charlie"] == 300.0
    finally:
        os.unlink(path)
test()""",
        solution="""import sqlite3
def revenue_by_customer(path):
    conn = sqlite3.connect(path)
    cursor = conn.execute(
        "SELECT customer, SUM(amount) as total FROM orders GROUP BY customer"
    )
    result = {row[0]: row[1] for row in cursor.fetchall()}
    conn.close()
    return result""",
        hints=["Use SQL GROUP BY with SUM() for aggregation"]
    ))

    tasks.append(_task(
        tid="file_050",
        category="file_processing",
        difficulty="hard",
        description="Write a function that reads a file, computes a rolling hash (Rabin-Karp style), and finds all positions of a pattern in the file.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    content = "abcabcabc"
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(content)
        path = f.name
    try:
        positions = find_pattern(path, "abc")
        assert positions == [0, 3, 6]
    finally:
        os.unlink(path)
test()""",
        solution="""def find_pattern(path, pattern):
    with open(path, 'r') as f:
        content = f.read()
    positions = []
    plen = len(pattern)
    for i in range(len(content) - plen + 1):
        if content[i:i+plen] == pattern:
            positions.append(i)
    return positions""",
        hints=["Slide a window of pattern length across the file content"]
    ))

    tasks.append(_task(
        tid="file_051",
        category="file_processing",
        difficulty="hard",
        description="Write a function that converts a directory of images (simulated as binary files with magic bytes) to a ZIP archive with metadata (filename, size, modification time).",
        starter_code="",
        test_code="""import tempfile, os, zipfile, time
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        for name in ["img1.dat", "img2.dat", "img3.dat"]:
            p = Path(base, name)
            p.write_bytes(b"\\x89PNG\\x00\\x00" + os.urandom(100))
            os.utime(p, (time.time(), time.time()))
        archive = os.path.join(base, "images.zip")
        archive_images(base, archive)
        with zipfile.ZipFile(archive, 'r') as zf:
            names = zf.namelist()
            assert len(names) == 3
            for info in zf.infolist():
                assert info.file_size > 0
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import os, zipfile
from pathlib import Path
def archive_images(source_dir, archive_path):
    archive_resolved = Path(archive_path).resolve()
    with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for path in Path(source_dir).iterdir():
            if path.is_file() and path.resolve() != archive_resolved:
                zf.write(str(path), path.name)""",
        hints=["Iterate files and add each to the ZIP archive, excluding the archive itself"]
    ))

    tasks.append(_task(
        tid="file_052",
        category="file_processing",
        difficulty="hard",
        description="Write a function that performs a diff between two text files and returns a list of differences. Each difference should indicate the line number and whether it was added, removed, or changed.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    f1 = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
    f1.write("line1\\nline2\\nline3\\n")
    f1.close()
    f2 = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
    f2.write("line1\\nmodified\\nline3\\n")
    f2.close()
    try:
        diffs = diff_files(f1.name, f2.name)
        assert len(diffs) >= 1
        types = [d["type"] for d in diffs]
        assert "removed" in types or "changed" in types
    finally:
        os.unlink(f1.name)
        os.unlink(f2.name)
test()""",
        solution="""def diff_files(path1, path2):
    with open(path1, 'r') as f1, open(path2, 'r') as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()
    diffs = []
    max_lines = max(len(lines1), len(lines2))
    for i in range(max_lines):
        l1 = lines1[i].rstrip('\\n') if i < len(lines1) else None
        l2 = lines2[i].rstrip('\\n') if i < len(lines2) else None
        if l1 is None:
            diffs.append({"line": i + 1, "type": "added", "content": l2})
        elif l2 is None:
            diffs.append({"line": i + 1, "type": "removed", "content": l1})
        elif l1 != l2:
            diffs.append({"line": i + 1, "type": "changed", "old": l1, "new": l2})
    return diffs""",
        hints=["Compare files line by line and track additions, removals, and changes"]
    ))

    tasks.append(_task(
        tid="file_053",
        category="file_processing",
        difficulty="hard",
        description="Write a function that implements a simple key-value store using SQLite. Support put, get, delete, and list operations.",
        starter_code="",
        test_code="""import tempfile, os
def test():
    path = os.path.join(tempfile.gettempdir(), 'kvstore.db')
    try:
        store = KeyValueStore(path)
        store.put("name", "Alice")
        store.put("age", "30")
        assert store.get("name") == "Alice"
        assert store.get("age") == "30"
        assert store.get("missing") is None
        keys = sorted(store.list_all())
        assert keys == ["age", "name"]
        store.delete("age")
        assert store.get("age") is None
        store.close()
    finally:
        os.unlink(path)
test()""",
        solution="""import sqlite3
class KeyValueStore:
    def __init__(self, path):
        self.conn = sqlite3.connect(path)
        self.conn.execute("CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY, value TEXT)")
        self.conn.commit()
    def put(self, key, value):
        self.conn.execute("INSERT OR REPLACE INTO kv (key, value) VALUES (?, ?)", (key, str(value)))
        self.conn.commit()
    def get(self, key):
        cursor = self.conn.execute("SELECT value FROM kv WHERE key = ?", (key,))
        row = cursor.fetchone()
        return row[0] if row else None
    def delete(self, key):
        self.conn.execute("DELETE FROM kv WHERE key = ?", (key,))
        self.conn.commit()
    def list_all(self):
        cursor = self.conn.execute("SELECT key FROM kv")
        return [row[0] for row in cursor.fetchall()]
    def close(self):
        self.conn.close()""",
        hints=["Use INSERT OR REPLACE for upsert behavior"]
    ))

    tasks.append(_task(
        tid="file_054",
        category="file_processing",
        difficulty="hard",
        description="Write a function that monitors a file for changes by polling. The function should detect if the file was modified, deleted, or created within a timeout period.",
        starter_code="",
        test_code="""import tempfile, os, time, threading
def test():
    path = os.path.join(tempfile.gettempdir(), 'watch_test.txt')
    try:
        with open(path, 'w') as f:
            f.write("initial")
        original_mtime = os.path.getmtime(path)
        def modify():
            time.sleep(0.1)
            with open(path, 'w') as f:
                f.write("modified")
        t = threading.Thread(target=modify)
        t.start()
        result = watch_file(path, timeout=2.0, poll_interval=0.05)
        t.join()
        assert result == "modified", f"Expected 'modified', got {result}"
    finally:
        if os.path.exists(path):
            os.unlink(path)
test()""",
        solution="""import os, time
def watch_file(path, timeout=5.0, poll_interval=0.5):
    start_time = time.time()
    existed = os.path.exists(path)
    last_mtime = os.path.getmtime(path) if existed else 0
    while time.time() - start_time < timeout:
        time.sleep(poll_interval)
        if not os.path.exists(path):
            return "deleted"
        current_mtime = os.path.getmtime(path)
        if current_mtime != last_mtime:
            return "modified"
    return "timeout" if existed else "not_found" """,
        hints=["Poll os.path.getmtime() to detect modifications"]
    ))

    tasks.append(_task(
        tid="file_055",
        category="file_processing",
        difficulty="hard",
        description="Write a function that compresses data using bz2 and writes it to a file, then reads it back decompressed.",
        starter_code="",
        test_code="""import tempfile, os, bz2
def test():
    path = os.path.join(tempfile.gettempdir(), 'test.bz2')
    original = "test data " * 1000
    try:
        compress_bz2(path, original)
        assert os.path.exists(path)
        result = decompress_bz2(path)
        assert result == original
    finally:
        os.unlink(path)
test()""",
        solution="""import bz2
def compress_bz2(path, data):
    with bz2.open(path, 'wt', encoding='utf-8') as f:
        f.write(data)
def decompress_bz2(path):
    with bz2.open(path, 'rt', encoding='utf-8') as f:
        return f.read()""",
        hints=["bz2.open works similarly to gzip.open"]
    ))

    # ── EXPERT (file_056 to file_060) ───────────────────────────────────

    tasks.append(_task(
        tid="file_056",
        category="file_processing",
        difficulty="expert",
        description="Write a function that implements a concurrent file processor. Given a list of files, process them in parallel using a thread pool, applying a transformation function to each file's content and writing results to output files.",
        starter_code="",
        test_code="""import tempfile, os, concurrent.futures
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        for i in range(10):
            Path(base, f"input_{i}.txt").write_text(f"content {i}")
        output_dir = os.path.join(base, "output")
        os.makedirs(output_dir)
        def transform(content):
            return content.upper()
        process_files_parallel(base, output_dir, transform, max_workers=4)
        for i in range(10):
            out_path = os.path.join(output_dir, f"input_{i}.txt")
            assert os.path.exists(out_path), f"Output file {out_path} missing"
            with open(out_path) as f:
                assert f.read() == f"CONTENT {i}"
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import os, concurrent.futures
from pathlib import Path
def process_file(args):
    input_path, output_path, transform = args
    with open(input_path, 'r') as f:
        content = f.read()
    result = transform(content)
    with open(output_path, 'w') as f:
        f.write(result)
def process_files_parallel(input_dir, output_dir, transform, max_workers=4):
    tasks = []
    for path in Path(input_dir).iterdir():
        if path.is_file():
            out_path = os.path.join(output_dir, path.name)
            tasks.append((str(path), out_path, transform))
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        executor.map(process_file, tasks)""",
        hints=["Use concurrent.futures.ThreadPoolExecutor for parallel processing"]
    ))

    tasks.append(_task(
        tid="file_057",
        category="file_processing",
        difficulty="expert",
        description="Write a function that implements a streaming JSON parser that processes a JSON file line by line (JSON Lines format) without loading the entire file into memory.",
        starter_code="",
        test_code="""import tempfile, os, json
def test():
    records = [{"id": i, "data": f"record_{i}"} for i in range(1000)]
    path = os.path.join(tempfile.gettempdir(), 'stream.jsonl')
    try:
        with open(path, 'w') as f:
            for record in records:
                f.write(json.dumps(record) + "\\n")
        count = 0
        total_id = 0
        for record in stream_jsonl(path):
            count += 1
            total_id += record["id"]
        assert count == 1000
        assert total_id == sum(range(1000))
    finally:
        os.unlink(path)
test()""",
        solution="""import json
def stream_jsonl(path):
    with open(path, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)""",
        hints=["Read line by line and parse each line as a separate JSON object"]
    ))

    tasks.append(_task(
        tid="file_058",
        category="file_processing",
        difficulty="expert",
        description="Write a function that implements a two-pass file processor: first pass collects metadata (file sizes, line counts), second pass processes content based on collected metadata.",
        starter_code="",
        test_code="""import tempfile, os
from pathlib import Path
def test():
    base = tempfile.mkdtemp()
    try:
        for name, content in [("small.txt", "short"), ("medium.txt", "a" * 500), ("large.txt", "b" * 2000)]:
            Path(base, name).write_text(content)
        results = two_pass_process(base, lambda content: content.upper())
        assert len(results) == 3
        for r in results:
            assert "metadata" in r
            assert "processed_content" in r
            assert r["metadata"]["line_count"] >= 1
    finally:
        import shutil
        shutil.rmtree(base)
test()""",
        solution="""import os
from pathlib import Path
def two_pass_process(directory, process_func):
    metadata = {}
    for path in Path(directory).iterdir():
        if path.is_file():
            with open(path, 'r') as f:
                content = f.read()
            metadata[str(path)] = {
                "size_bytes": len(content.encode('utf-8')),
                "line_count": content.count('\\n') + (1 if content and not content.endswith('\\n') else 0),
            }
    results = []
    for path in Path(directory).iterdir():
        if path.is_file():
            with open(path, 'r') as f:
                content = f.read()
            processed = process_func(content)
            results.append({
                "path": str(path),
                "metadata": metadata[str(path)],
                "processed_content": processed
            })
    return results""",
        hints=["First pass: read all files to collect metadata. Second pass: process based on metadata."]
    ))

    tasks.append(_task(
        tid="file_059",
        category="file_processing",
        difficulty="expert",
        description="Write a function that implements a file-based message queue. Producers append JSON messages to a file, consumers read and process them, with support for acknowledgment (removing processed messages).",
        starter_code="",
        test_code="""import tempfile, os, json, threading
def test():
    path = os.path.join(tempfile.gettempdir(), 'queue.json')
    try:
        queue = FileQueue(path)
        queue.enqueue({"task": "process_data", "id": 1})
        queue.enqueue({"task": "send_email", "id": 2})
        assert queue.size() == 2
        msg = queue.dequeue()
        assert msg["task"] == "process_data"
        assert queue.size() == 1
        queue.enqueue({"task": "backup", "id": 3})
        assert queue.size() == 2
        all_msgs = queue.drain()
        assert len(all_msgs) == 2
        assert queue.size() == 0
    finally:
        os.unlink(path)
test()""",
        solution="""import json, os, tempfile
class FileQueue:
    def __init__(self, path):
        self.path = path
        if not os.path.exists(path):
            with open(path, 'w') as f:
                json.dump([], f)
    def _read(self):
        with open(self.path, 'r') as f:
            return json.load(f)
    def _write(self, messages):
        with open(self.path, 'w') as f:
            json.dump(messages, f)
    def enqueue(self, message):
        messages = self._read()
        messages.append(message)
        self._write(messages)
    def dequeue(self):
        messages = self._read()
        if not messages:
            return None
        msg = messages.pop(0)
        self._write(messages)
        return msg
    def size(self):
        return len(self._read())
    def drain(self):
        messages = self._read()
        self._write([])
        return messages""",
        hints=["Store messages as a JSON array and manage with pop/append operations"]
    ))

    tasks.append(_task(
        tid="file_060",
        category="file_processing",
        difficulty="expert",
        description="Write a function that implements a file-based rate limiter. Track request counts per user in a file, enforcing a maximum number of requests within a time window.",
        starter_code="",
        test_code="""import tempfile, os, json, time
def test():
    path = os.path.join(tempfile.gettempdir(), 'ratelimit.json')
    try:
        limiter = RateLimiter(path, max_requests=3, window_seconds=1)
        assert limiter.allow("user1") == True
        assert limiter.allow("user1") == True
        assert limiter.allow("user1") == True
        assert limiter.allow("user1") == False
        assert limiter.allow("user2") == True
        assert limiter.get_count("user1") == 3
        time.sleep(1.1)
        assert limiter.allow("user1") == True
    finally:
        os.unlink(path)
test()""",
        solution="""import json, os, time
class RateLimiter:
    def __init__(self, path, max_requests=100, window_seconds=60):
        self.path = path
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._load()
    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, 'r') as f:
                self.data = json.load(f)
        else:
            self.data = {}
    def _save(self):
        with open(self.path, 'w') as f:
            json.dump(self.data, f)
    def _cleanup(self, user):
        if user in self.data:
            now = time.time()
            self.data[user] = [
                t for t in self.data[user]
                if now - t < self.window_seconds
            ]
    def allow(self, user):
        self._cleanup(user)
        if user not in self.data:
            self.data[user] = []
        if len(self.data[user]) < self.max_requests:
            self.data[user].append(time.time())
            self._save()
            return True
        self._save()
        return False
    def get_count(self, user):
        self._cleanup(user)
        return len(self.data.get(user, []))""",
        hints=["Track timestamps of requests and filter by the time window"]
    ))

    return tasks
