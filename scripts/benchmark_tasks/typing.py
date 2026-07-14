import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    tasks.append(_task(
        'typing_001', "typing", 'easy',
        description='Add type annotations to this function that takes two integers and returns their sum.',
        starter_code='def add(a, b):\n    return a + b',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['add']\n    sig = inspect.signature(fn)\n    assert sig.parameters['a'].annotation is not inspect.Parameter.empty, 'a has no annotation'\n    assert sig.parameters['b'].annotation is not inspect.Parameter.empty, 'b has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='def add(a: int, b: int) -> int:\n    return a + b',
        hints=['Use int for both parameters and int for the return type.']
    ))
    tasks.append(_task(
        'typing_002', "typing", 'easy',
        description='Annotate this function that checks if a string is empty.',
        starter_code='def is_empty(s):\n    return len(s) == 0',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['is_empty']\n    sig = inspect.signature(fn)\n    assert sig.parameters['s'].annotation is not inspect.Parameter.empty, 's has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='def is_empty(s: str) -> bool:\n    return len(s) == 0',
        hints=['Parameter is str, return is bool.']
    ))
    tasks.append(_task(
        'typing_003', "typing", 'easy',
        description='Annotate this function that converts Celsius to Fahrenheit.',
        starter_code='def celsius_to_fahrenheit(celsius):\n    return celsius * 9/5 + 32',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['celsius_to_fahrenheit']\n    sig = inspect.signature(fn)\n    assert sig.parameters['celsius'].annotation is not inspect.Parameter.empty, 'celsius has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='def celsius_to_fahrenheit(celsius: float) -> float:\n    return celsius * 9/5 + 32',
        hints=['Both parameter and return type should be float.']
    ))
    tasks.append(_task(
        'typing_004', "typing", 'easy',
        description='Add type annotations to this function that joins a list of strings with a separator.',
        starter_code='def join_words(words, sep):\n    return sep.join(words)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['join_words']\n    sig = inspect.signature(fn)\n    assert sig.parameters['words'].annotation is not inspect.Parameter.empty, 'words has no annotation'\n    assert sig.parameters['sep'].annotation is not inspect.Parameter.empty, 'sep has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import List\ndef join_words(words: List[str], sep: str) -> str:\n    return sep.join(words)',
        hints=['Use List[str] for the words parameter.']
    ))
    tasks.append(_task(
        'typing_005', "typing", 'easy',
        description='Annotate this function that returns the length of a list.',
        starter_code='def list_length(items):\n    return len(items)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['list_length']\n    sig = inspect.signature(fn)\n    assert sig.parameters['items'].annotation is not inspect.Parameter.empty, 'items has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import List\ndef list_length(items: List) -> int:\n    return len(items)',
        hints=['Use List for the items parameter and int for return.']
    ))
    tasks.append(_task(
        'typing_006', "typing", 'easy',
        description='Annotate this function that checks if a number is positive.',
        starter_code='def is_positive(n):\n    return n > 0',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['is_positive']\n    sig = inspect.signature(fn)\n    assert sig.parameters['n'].annotation is not inspect.Parameter.empty, 'n has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='def is_positive(n: float) -> bool:\n    return n > 0',
        hints=['Use float for the parameter and bool for return.']
    ))
    tasks.append(_task(
        'typing_007', "typing", 'easy',
        description='Add type annotations to this function that takes a name and age, returning a formatted string.',
        starter_code="def greet(name, age):\n    return f'Hello {name}, you are {age} years old.'",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['greet']\n    sig = inspect.signature(fn)\n    assert sig.parameters['name'].annotation is not inspect.Parameter.empty, 'name has no annotation'\n    assert sig.parameters['age'].annotation is not inspect.Parameter.empty, 'age has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="def greet(name: str, age: int) -> str:\n    return f'Hello {name}, you are {age} years old.'",
        hints=['name is str, age is int, return is str.']
    ))
    tasks.append(_task(
        'typing_008', "typing", 'easy',
        description='Annotate this function that returns the maximum of two values.',
        starter_code='def max_of_two(a, b):\n    return a if a > b else b',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['max_of_two']\n    sig = inspect.signature(fn)\n    assert sig.parameters['a'].annotation is not inspect.Parameter.empty, 'a has no annotation'\n    assert sig.parameters['b'].annotation is not inspect.Parameter.empty, 'b has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='def max_of_two(a: int, b: int) -> int:\n    return a if a > b else b',
        hints=['Use int for both parameters and return type.']
    ))
    tasks.append(_task(
        'typing_009', "typing", 'easy',
        description='Annotate this function that returns a dictionary mapping words to their lengths.',
        starter_code='def word_lengths(words):\n    return {w: len(w) for w in words}',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['word_lengths']\n    sig = inspect.signature(fn)\n    assert sig.parameters['words'].annotation is not inspect.Parameter.empty, 'words has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import List, Dict\ndef word_lengths(words: List[str]) -> Dict[str, int]:\n    return {w: len(w) for w in words}',
        hints=['Use List[str] for input, Dict[str, int] for return.']
    ))
    tasks.append(_task(
        'typing_010', "typing", 'easy',
        description='Annotate this function that returns a tuple of the first and last elements of a list.',
        starter_code='def first_last(items):\n    return (items[0], items[-1])',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['first_last']\n    sig = inspect.signature(fn)\n    assert sig.parameters['items'].annotation is not inspect.Parameter.empty, 'items has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import List, Tuple\ndef first_last(items: List[int]) -> Tuple[int, int]:\n    return (items[0], items[-1])',
        hints=['Use List[int] for input, Tuple[int, int] for return.']
    ))
    tasks.append(_task(
        'typing_011', "typing", 'easy',
        description='Annotate this function that returns None but prints a message.',
        starter_code='def print_message(msg):\n    print(msg)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['print_message']\n    sig = inspect.signature(fn)\n    assert sig.parameters['msg'].annotation is not inspect.Parameter.empty, 'msg has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='def print_message(msg: str) -> None:\n    print(msg)',
        hints=['Parameter is str, return type is None.']
    ))
    tasks.append(_task(
        'typing_012', "typing", 'easy',
        description='Annotate this function that checks if a value is in a list.',
        starter_code='def contains(items, value):\n    return value in items',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['contains']\n    sig = inspect.signature(fn)\n    assert sig.parameters['items'].annotation is not inspect.Parameter.empty, 'items has no annotation'\n    assert sig.parameters['value'].annotation is not inspect.Parameter.empty, 'value has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import List, Any\ndef contains(items: List[Any], value: Any) -> bool:\n    return value in items',
        hints=['Use List[Any] for items, Any for value, bool for return.']
    ))
    tasks.append(_task(
        'typing_013', "typing", 'medium',
        description='Annotate this function that accepts either an int or a string and returns a string.',
        starter_code='def to_string(value):\n    return str(value)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['to_string']\n    sig = inspect.signature(fn)\n    assert sig.parameters['value'].annotation is not inspect.Parameter.empty, 'value has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Union\ndef to_string(value: Union[int, str]) -> str:\n    return str(value)',
        hints=['Use Union[int, str] for the parameter type.']
    ))
    tasks.append(_task(
        'typing_014', "typing", 'medium',
        description='Annotate this function that accepts an optional string and returns a greeting.',
        starter_code="def get_greeting(name=None):\n    if name is None:\n        name = 'World'\n    return f'Hello, {name}!'",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['get_greeting']\n    sig = inspect.signature(fn)\n    assert sig.parameters['name'].annotation is not inspect.Parameter.empty, 'name has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Optional\ndef get_greeting(name: Optional[str] = None) -> str:\n    if name is None:\n        name = 'World'\n    return f'Hello, {name}!'",
        hints=['Use Optional[str] for the name parameter.']
    ))
    tasks.append(_task(
        'typing_015', "typing", 'medium',
        description='Define a type alias called IntList for a list of integers, then annotate a sum function using it.',
        starter_code='from typing import List\n# Define IntList alias here\n\ndef sum_list(numbers):\n    return sum(numbers)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['sum_list']\n    sig = inspect.signature(fn)\n    assert sig.parameters['numbers'].annotation is not inspect.Parameter.empty\n    assert sig.return_annotation is not inspect.Parameter.empty\n    assert 'IntList' in solution\n    return True",
        solution='from typing import List\nIntList = List[int]\n\ndef sum_list(numbers: IntList) -> int:\n    return sum(numbers)',
        hints=['Define IntList = List[int] as a type alias.']
    ))
    tasks.append(_task(
        'typing_016', "typing", 'medium',
        description='Annotate this function that takes a callback function and applies it to a value.',
        starter_code='def apply(func, value):\n    return func(value)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['apply']\n    sig = inspect.signature(fn)\n    assert sig.parameters['func'].annotation is not inspect.Parameter.empty, 'func has no annotation'\n    assert sig.parameters['value'].annotation is not inspect.Parameter.empty, 'value has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Callable\ndef apply(func: Callable[[int], int], value: int) -> int:\n    return func(value)',
        hints=['Use Callable[[int], int] for func.']
    ))
    tasks.append(_task(
        'typing_017', "typing", 'medium',
        description='Annotate this function that counts occurrences of items and returns a dictionary.',
        starter_code='def parse_counts(items):\n    result = {}\n    for item in items:\n        result[item] = result.get(item, 0) + 1\n    return result',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['parse_counts']\n    sig = inspect.signature(fn)\n    assert sig.parameters['items'].annotation is not inspect.Parameter.empty, 'items has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import List, Dict\ndef parse_counts(items: List[str]) -> Dict[str, int]:\n    result = {}\n    for item in items:\n        result[item] = result.get(item, 0) + 1\n    return result',
        hints=['Use List[str] for input, Dict[str, int] for return.']
    ))
    tasks.append(_task(
        'typing_018', "typing", 'medium',
        description='Annotate this function using a TypeVar so it returns the first element of any list.',
        starter_code='from typing import TypeVar, List\nT = None  # Define TypeVar here\n\ndef first(items):\n    return items[0]',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['first']\n    sig = inspect.signature(fn)\n    assert sig.parameters['items'].annotation is not inspect.Parameter.empty, 'items has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import TypeVar, List\nT = TypeVar('T')\n\ndef first(items: List[T]) -> T:\n    return items[0]",
        hints=["Define T = TypeVar('T') and use it in the signature."]
    ))
    tasks.append(_task(
        'typing_019', "typing", 'medium',
        description='Annotate this generic function that filters a list based on a predicate function.',
        starter_code='def filter_list(items, predicate):\n    return [x for x in items if predicate(x)]',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['filter_list']\n    sig = inspect.signature(fn)\n    assert sig.parameters['items'].annotation is not inspect.Parameter.empty, 'items has no annotation'\n    assert sig.parameters['predicate'].annotation is not inspect.Parameter.empty, 'predicate has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import TypeVar, List, Callable\nT = TypeVar('T')\ndef filter_list(items: List[T], predicate: Callable[[T], bool]) -> List[T]:\n    return [x for x in items if predicate(x)]",
        hints=['Use TypeVar for element type, Callable[[T], bool] for predicate.']
    ))
    tasks.append(_task(
        'typing_020', "typing", 'medium',
        description='Annotate this function that accepts a TypedDict representing a user profile.',
        starter_code='from typing import TypedDict\n\nclass UserProfile(TypedDict):\n    name: str\n    age: int\n    email: str\n\ndef format_profile(profile):\n    return f"{profile[\'name\']} ({profile[\'email\']})"',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['format_profile']\n    sig = inspect.signature(fn)\n    assert sig.parameters['profile'].annotation is not inspect.Parameter.empty, 'profile has no annotation'\n    return True",
        solution='from typing import TypedDict\n\nclass UserProfile(TypedDict):\n    name: str\n    age: int\n    email: str\n\ndef format_profile(profile: UserProfile) -> str:\n    return f"{profile[\'name\']} ({profile[\'email\']})"',
        hints=['Use the UserProfile type for the profile parameter.']
    ))
    tasks.append(_task(
        'typing_021', "typing", 'medium',
        description='Annotate this function using Literal to restrict a parameter to specific HTTP status codes.',
        starter_code="def get_status(code):\n    statuses = {200: 'OK', 404: 'Not Found', 500: 'Error'}\n    return statuses.get(code, 'Unknown')",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['get_status']\n    sig = inspect.signature(fn)\n    assert sig.parameters['code'].annotation is not inspect.Parameter.empty, 'code has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Literal\ndef get_status(code: Literal[200, 404, 500]) -> str:\n    statuses = {200: 'OK', 404: 'Not Found', 500: 'Error'}\n    return statuses.get(code, 'Unknown')",
        hints=['Use Literal[200, 404, 500] for the code parameter.']
    ))
    tasks.append(_task(
        'typing_022', "typing", 'medium',
        description='Add proper type annotations to this dataclass with x and y float fields.',
        starter_code='from dataclasses import dataclass\n\n@dataclass\nclass Point:\n    x = 0\n    y = 0',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    cls = mod['Point']\n    assert hasattr(cls, '__dataclass_fields__'), 'Not a dataclass'\n    hints = cls.__dataclass_fields__\n    assert 'x' in hints\n    assert 'y' in hints\n    return True",
        solution='from dataclasses import dataclass\n\n@dataclass\nclass Point:\n    x: float = 0.0\n    y: float = 0.0',
        hints=['Add type annotations: x: float and y: float.']
    ))
    tasks.append(_task(
        'typing_023', "typing", 'medium',
        description='Annotate this function that returns a tuple containing a string, an integer, and a boolean.',
        starter_code="def get_user_info():\n    return ('Alice', 30, True)",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['get_user_info']\n    sig = inspect.signature(fn)\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Tuple\ndef get_user_info() -> Tuple[str, int, bool]:\n    return ('Alice', 30, True)",
        hints=['Use Tuple[str, int, bool] as the return type.']
    ))
    tasks.append(_task(
        'typing_024', "typing", 'medium',
        description='Annotate this generic function that takes a dictionary and returns a list of its keys.',
        starter_code='def get_keys(mapping):\n    return list(mapping.keys())',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['get_keys']\n    sig = inspect.signature(fn)\n    assert sig.parameters['mapping'].annotation is not inspect.Parameter.empty, 'mapping has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Dict, List, TypeVar\nK = TypeVar('K')\nV = TypeVar('V')\ndef get_keys(mapping: Dict[K, V]) -> List[K]:\n    return list(mapping.keys())",
        hints=['Use TypeVars for dict keys and values.']
    ))
    tasks.append(_task(
        'typing_025', "typing", 'medium',
        description='Annotate this function to batch a list into chunks of a given size, using a TypeVar.',
        starter_code="from typing import TypeVar, List\nT = TypeVar('T')\n\ndef batch(items, size):\n    return [items[i:i+size] for i in range(0, len(items), size)]",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['batch']\n    sig = inspect.signature(fn)\n    assert sig.parameters['items'].annotation is not inspect.Parameter.empty, 'items has no annotation'\n    assert sig.parameters['size'].annotation is not inspect.Parameter.empty, 'size has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import TypeVar, List\nT = TypeVar('T')\ndef batch(items: List[T], size: int) -> List[List[T]]:\n    return [items[i:i+size] for i in range(0, len(items), size)]",
        hints=['Use TypeVar T for elements, int for size, return List[List[T]].']
    ))
    tasks.append(_task(
        'typing_026', "typing", 'medium',
        description='Annotate this function that takes a class and returns an instance of it.',
        starter_code='def make_instance(cls):\n    return cls()',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['make_instance']\n    sig = inspect.signature(fn)\n    assert sig.parameters['cls'].annotation is not inspect.Parameter.empty, 'cls has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Type, TypeVar\nT = TypeVar('T')\ndef make_instance(cls: Type[T]) -> T:\n    return cls()",
        hints=['Use Type[T] for the cls parameter.']
    ))
    tasks.append(_task(
        'typing_027', "typing", 'medium',
        description='Annotate this function that takes a callback with two int arguments and returns its result.',
        starter_code='def apply_two(func, a, b):\n    return func(a, b)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['apply_two']\n    sig = inspect.signature(fn)\n    assert sig.parameters['func'].annotation is not inspect.Parameter.empty, 'func has no annotation'\n    assert sig.parameters['a'].annotation is not inspect.Parameter.empty, 'a has no annotation'\n    assert sig.parameters['b'].annotation is not inspect.Parameter.empty, 'b has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Callable\ndef apply_two(func: Callable[[int, int], int], a: int, b: int) -> int:\n    return func(a, b)',
        hints=['Use Callable[[int, int], int] for func.']
    ))
    tasks.append(_task(
        'typing_028', "typing", 'medium',
        description='Annotate this class with a ClassVar for MAX_RETRIES and a function that reads it.',
        starter_code='class Config:\n    MAX_RETRIES = 3\n\ndef get_max_retries(config):\n    return config.MAX_RETRIES',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['get_max_retries']\n    sig = inspect.signature(fn)\n    assert sig.parameters['config'].annotation is not inspect.Parameter.empty, 'config has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import ClassVar\nclass Config:\n    MAX_RETRIES: ClassVar[int] = 3\n\ndef get_max_retries(config: Config) -> int:\n    return config.MAX_RETRIES',
        hints=['Use ClassVar[int] for the class attribute.']
    ))
    tasks.append(_task(
        'typing_029', "typing", 'medium',
        description='Annotate this function that merges two dictionaries into one using TypeVars.',
        starter_code='def merge_dicts(a, b):\n    return {**a, **b}',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['merge_dicts']\n    sig = inspect.signature(fn)\n    assert sig.parameters['a'].annotation is not inspect.Parameter.empty, 'a has no annotation'\n    assert sig.parameters['b'].annotation is not inspect.Parameter.empty, 'b has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Dict, TypeVar\nK = TypeVar('K')\nV = TypeVar('V')\ndef merge_dicts(a: Dict[K, V], b: Dict[K, V]) -> Dict[K, V]:\n    return {**a, **b}",
        hints=['Use TypeVars K and V for dictionary keys and values.']
    ))
    tasks.append(_task(
        'typing_030', "typing", 'medium',
        description='Annotate this function that takes a variable number of integers and returns their sum.',
        starter_code='def sum_all(*args):\n    return sum(args)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['sum_all']\n    sig = inspect.signature(fn)\n    assert sig.return_annotation is not inspect.Parameter.empty\n    return True",
        solution='def sum_all(*args: int) -> int:\n    return sum(args)',
        hints=['Use *args: int to accept variable number of integers.']
    ))
    tasks.append(_task(
        'typing_031', "typing", 'medium',
        description='Annotate this function that takes keyword arguments of string values and returns a joined string.',
        starter_code="def join_all(**kwargs):\n    return ', '.join(f'{k}={v}' for k, v in kwargs.items())",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['join_all']\n    sig = inspect.signature(fn)\n    assert sig.return_annotation is not inspect.Parameter.empty\n    return True",
        solution="def join_all(**kwargs: str) -> str:\n    return ', '.join(f'{k}={v}' for k, v in kwargs.items())",
        hints=['Use **kwargs: str for keyword arguments.']
    ))
    tasks.append(_task(
        'typing_032', "typing", 'medium',
        description='Annotate this function that takes a default value and an optional override, returning the effective value.',
        starter_code='def resolve_value(default, override=None):\n    return override if override is not None else default',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['resolve_value']\n    sig = inspect.signature(fn)\n    assert sig.parameters['default'].annotation is not inspect.Parameter.empty, 'default has no annotation'\n    assert sig.parameters['override'].annotation is not inspect.Parameter.empty, 'override has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Optional\ndef resolve_value(default: str, override: Optional[str] = None) -> str:\n    return override if override is not None else default',
        hints=['Use Optional[str] for the override parameter.']
    ))
    tasks.append(_task(
        'typing_033', "typing", 'medium',
        description='Annotate this function that uses a Protocol to accept any object with a .read() method.',
        starter_code='from typing import Protocol\n\nclass Readable(Protocol):\n    def read(self) -> str: ...\n\ndef read_all(source):\n    return source.read()',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['read_all']\n    sig = inspect.signature(fn)\n    assert sig.parameters['source'].annotation is not inspect.Parameter.empty, 'source has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Protocol\n\nclass Readable(Protocol):\n    def read(self) -> str: ...\n\ndef read_all(source: Readable) -> str:\n    return source.read()',
        hints=['Use the Readable protocol for the source parameter.']
    ))
    tasks.append(_task(
        'typing_034', "typing", 'medium',
        description='Annotate this function that narrows a Union type using isinstance checks.',
        starter_code="def describe(value):\n    if isinstance(value, int):\n        return f'Integer: {value}'\n    elif isinstance(value, str):\n        return f'String: {value}'\n    else:\n        return f'Other: {value}'",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['describe']\n    sig = inspect.signature(fn)\n    assert sig.parameters['value'].annotation is not inspect.Parameter.empty, 'value has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Union\ndef describe(value: Union[int, str, float]) -> str:\n    if isinstance(value, int):\n        return f'Integer: {value}'\n    elif isinstance(value, str):\n        return f'String: {value}'\n    else:\n        return f'Other: {value}'",
        hints=['Use Union[int, str, float] for the parameter.']
    ))
    tasks.append(_task(
        'typing_035', "typing", 'medium',
        description='Annotate this function with Annotated to add metadata to parameters.',
        starter_code="from typing import Annotated\n\ndef create_user(name, age):\n    return {'name': name, 'age': age}",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['create_user']\n    sig = inspect.signature(fn)\n    assert sig.parameters['name'].annotation is not inspect.Parameter.empty, 'name has no annotation'\n    assert sig.parameters['age'].annotation is not inspect.Parameter.empty, 'age has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Annotated\ndef create_user(name: Annotated[str, 'non-empty'], age: Annotated[int, 'positive']) -> dict:\n    return {'name': name, 'age': age}",
        hints=["Use Annotated[str, 'non-empty'] for name, Annotated[int, 'positive'] for age."]
    ))
    tasks.append(_task(
        'typing_036', "typing", 'medium',
        description='Annotate this function that returns a Callable type representing a function that takes an int and returns a bool.',
        starter_code='def make_checker(threshold):\n    return lambda x: x > threshold',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['make_checker']\n    sig = inspect.signature(fn)\n    assert sig.parameters['threshold'].annotation is not inspect.Parameter.empty, 'threshold has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Callable\ndef make_checker(threshold: int) -> Callable[[int], bool]:\n    return lambda x: x > threshold',
        hints=['Return type is Callable[[int], bool].']
    ))
    tasks.append(_task(
        'typing_037', "typing", 'medium',
        description='Annotate this function that accepts a dataclass with name and value fields.',
        starter_code="from dataclasses import dataclass\n\n@dataclass\nclass Entry:\n    name: str\n    value: int\n\ndef format_entry(entry):\n    return f'{entry.name}={entry.value}'",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['format_entry']\n    sig = inspect.signature(fn)\n    assert sig.parameters['entry'].annotation is not inspect.Parameter.empty, 'entry has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from dataclasses import dataclass\n\n@dataclass\nclass Entry:\n    name: str\n    value: int\n\ndef format_entry(entry: Entry) -> str:\n    return f'{entry.name}={entry.value}'",
        hints=['Use the Entry dataclass type for the parameter.']
    ))
    tasks.append(_task(
        'typing_038', "typing", 'medium',
        description='Annotate this function using overload: when given an int it returns a string, when given a string it returns an int.',
        starter_code='from typing import overload\n\n@overload\ndef convert(value): ...\n\n@overload\ndef convert(value): ...\n\ndef convert(value):\n    if isinstance(value, int):\n        return str(value)\n    return int(value)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['convert']\n    assert '@overload' in solution, 'Missing @overload decorator'\n    assert 'def convert(value: int) -> str' in solution, 'Missing proper overload signature'\n    return True",
        solution='from typing import overload\n\n@overload\ndef convert(value: int) -> str: ...\n\n@overload\ndef convert(value: str) -> int: ...\n\ndef convert(value):\n    if isinstance(value, int):\n        return str(value)\n    return int(value)',
        hints=['Add proper annotations to both @overload decorators.']
    ))
    tasks.append(_task(
        'typing_039', "typing", 'medium',
        description='Annotate this function that accepts an optional default and optional override, both strings.',
        starter_code="def pick_string(default=None, override=None):\n    if override is not None:\n        return override\n    if default is not None:\n        return default\n    return 'fallback'",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['pick_string']\n    sig = inspect.signature(fn)\n    assert sig.parameters['default'].annotation is not inspect.Parameter.empty, 'default has no annotation'\n    assert sig.parameters['override'].annotation is not inspect.Parameter.empty, 'override has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Optional\ndef pick_string(default: Optional[str] = None, override: Optional[str] = None) -> str:\n    if override is not None:\n        return override\n    if default is not None:\n        return default\n    return 'fallback'",
        hints=['Use Optional[str] for both parameters.']
    ))
    tasks.append(_task(
        'typing_040', "typing", 'medium',
        description='Annotate this function that returns a set of unique strings from a list.',
        starter_code='def unique_words(words):\n    return set(words)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['unique_words']\n    sig = inspect.signature(fn)\n    assert sig.parameters['words'].annotation is not inspect.Parameter.empty, 'words has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import List, Set\ndef unique_words(words: List[str]) -> Set[str]:\n    return set(words)',
        hints=['Use List[str] for input, Set[str] for return.']
    ))
    tasks.append(_task(
        'typing_041', "typing", 'medium',
        description='Annotate this function that takes a tuple of three ints and returns their product.',
        starter_code='def multiply_three(nums):\n    return nums[0] * nums[1] * nums[2]',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['multiply_three']\n    sig = inspect.signature(fn)\n    assert sig.parameters['nums'].annotation is not inspect.Parameter.empty, 'nums has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Tuple\ndef multiply_three(nums: Tuple[int, int, int]) -> int:\n    return nums[0] * nums[1] * nums[2]',
        hints=['Use Tuple[int, int, int] for the parameter.']
    ))
    tasks.append(_task(
        'typing_042', "typing", 'medium',
        description='Annotate this function using a bound TypeVar to accept only numeric types (int or float).',
        starter_code='from typing import TypeVar\nNum = None  # bound TypeVar here\n\ndef double(value):\n    return value * 2',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['double']\n    sig = inspect.signature(fn)\n    assert sig.parameters['value'].annotation is not inspect.Parameter.empty, 'value has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import TypeVar\nNum = TypeVar('Num', int, float)\n\ndef double(value: Num) -> Num:\n    return value * 2",
        hints=["Use TypeVar('Num', int, float) to bound to numeric types."]
    ))
    tasks.append(_task(
        'typing_043', "typing", 'hard',
        description='Write a TypeGuard function that checks if all items in a list are strings.',
        starter_code='from typing import TypeGuard\n\ndef all_strings(items):\n    return all(isinstance(x, str) for x in items)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['all_strings']\n    sig = inspect.signature(fn)\n    ann = sig.return_annotation\n    assert 'TypeGuard' in str(ann) or 'TypeGuard' in solution\n    return True",
        solution='from typing import TypeGuard, List\ndef all_strings(items: List[object]) -> TypeGuard[List[str]]:\n    return all(isinstance(x, str) for x in items)',
        hints=['Return TypeGuard[List[str]] to narrow the type.']
    ))
    tasks.append(_task(
        'typing_044', "typing", 'hard',
        description='Write a function using ParamSpec and Concatenate to prepend a string logger parameter to a callback.',
        starter_code="from typing import TypeVar, Callable, ParamSpec, Concatenate\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef add_logging(func):\n    def wrapper(logger, *args, **kwargs):\n        print(f'Calling {func.__name__}')\n        return func(*args, **kwargs)\n    return wrapper",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['add_logging']\n    sig = inspect.signature(fn)\n    ann = sig.parameters['func'].annotation\n    assert ann is not inspect.Parameter.empty\n    return True",
        solution="from typing import TypeVar, Callable, ParamSpec, Concatenate\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef add_logging(func: Callable[P, R]) -> Callable[Concatenate[str, P], R]:\n    def wrapper(logger: str, *args: P.args, **kwargs: P.kwargs) -> R:\n        print(f'Calling {func.__name__}')\n        return func(*args, **kwargs)\n    return wrapper",
        hints=['Use ParamSpec and Concatenate to add a logger parameter.']
    ))
    tasks.append(_task(
        'typing_045', "typing", 'hard',
        description='Write a generic Stack class with push, pop, and peek methods using TypeVar.',
        starter_code="from typing import TypeVar, Generic\nT = TypeVar('T')\n\nclass Stack:\n    def __init__(self):\n        self._items = []\n    def push(self, item):\n        self._items.append(item)\n    def pop(self):\n        return self._items.pop()\n    def peek(self):\n        return self._items[-1]\n    def is_empty(self):\n        return len(self._items) == 0",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    cls = mod['Stack']\n    assert 'Generic' in solution\n    return True",
        solution="from typing import TypeVar, Generic, List\nT = TypeVar('T')\n\nclass Stack(Generic[T]):\n    def __init__(self) -> None:\n        self._items: List[T] = []\n    def push(self, item: T) -> None:\n        self._items.append(item)\n    def pop(self) -> T:\n        return self._items.pop()\n    def peek(self) -> T:\n        return self._items[-1]\n    def is_empty(self) -> bool:\n        return len(self._items) == 0",
        hints=['Inherit from Generic[T] and annotate all methods.']
    ))
    tasks.append(_task(
        'typing_046', "typing", 'hard',
        description='Write a Protocol that requires a .name attribute and a .save() method, then write a function that accepts it.',
        starter_code='from typing import Protocol\n\nclass Persistable(Protocol):\n    pass\n\ndef save_entity(entity):\n    name = entity.name\n    entity.save()\n    return name',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['save_entity']\n    sig = inspect.signature(fn)\n    assert sig.parameters['entity'].annotation is not inspect.Parameter.empty, 'entity has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Protocol\n\nclass Persistable(Protocol):\n    name: str\n    def save(self) -> None: ...\n\ndef save_entity(entity: Persistable) -> str:\n    name = entity.name\n    entity.save()\n    return name',
        hints=['Define name: str and save() -> None in the Protocol.']
    ))
    tasks.append(_task(
        'typing_047', "typing", 'hard',
        description='Write a Generic class representing a Result type that holds either a value or an error, using two TypeVars.',
        starter_code="from typing import TypeVar, Generic\nT = TypeVar('T')\nE = TypeVar('E')\n\nclass Result:\n    def __init__(self, value=None, error=None):\n        self.value = value\n        self.error = error\n    def is_ok(self):\n        return self.error is None\n    def unwrap(self):\n        if self.error is not None:\n            raise self.error\n        return self.value",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    cls = mod['Result']\n    assert 'Generic' in solution\n    return True",
        solution="from typing import TypeVar, Generic, Optional\nT = TypeVar('T')\nE = TypeVar('E')\n\nclass Result(Generic[T, E]):\n    def __init__(self, value: Optional[T] = None, error: Optional[E] = None) -> None:\n        self.value = value\n        self.error = error\n    def is_ok(self) -> bool:\n        return self.error is None\n    def unwrap(self) -> T:\n        if self.error is not None:\n            raise self.error  # type: ignore\n        return self.value  # type: ignore",
        hints=['Use Generic[T, E] and Optional for value and error.']
    ))
    tasks.append(_task(
        'typing_048', "typing", 'hard',
        description='Annotate a function using @overload with three different input types: int returns str, str returns int, list returns its length.',
        starter_code='from typing import overload\n\n@overload\ndef process(value): ...\n\n@overload\ndef process(value): ...\n\n@overload\ndef process(value): ...\n\ndef process(value):\n    if isinstance(value, int):\n        return str(value)\n    elif isinstance(value, str):\n        return len(value)\n    else:\n        return len(value)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['process']\n    assert '@overload' in solution\n    assert 'def process(value: int) -> str' in solution\n    return True",
        solution='from typing import overload, List\n\n@overload\ndef process(value: int) -> str: ...\n\n@overload\ndef process(value: str) -> int: ...\n\n@overload\ndef process(value: List) -> int: ...\n\ndef process(value):\n    if isinstance(value, int):\n        return str(value)\n    elif isinstance(value, str):\n        return len(value)\n    else:\n        return len(value)',
        hints=['Add three @overload decorators with proper annotations.']
    ))
    tasks.append(_task(
        'typing_049', "typing", 'hard',
        description="Annotate a function decorator using ParamSpec that preserves the wrapped function's signature.",
        starter_code="from typing import TypeVar, Callable, ParamSpec\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef log_calls(func):\n    def wrapper(*args, **kwargs):\n        print(f'args={args}, kwargs={kwargs}')\n        return func(*args, **kwargs)\n    return wrapper",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['log_calls']\n    sig = inspect.signature(fn)\n    ann = sig.parameters['func'].annotation\n    assert ann is not inspect.Parameter.empty\n    return True",
        solution="from typing import TypeVar, Callable, ParamSpec\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef log_calls(func: Callable[P, R]) -> Callable[P, R]:\n    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:\n        print(f'args={args}, kwargs={kwargs}')\n        return func(*args, **kwargs)\n    return wrapper",
        hints=['Use Callable[P, R] for input and return type.']
    ))
    tasks.append(_task(
        'typing_050', "typing", 'hard',
        description='Write a function with a TypeGuard that narrows a list of objects to a list of integers.',
        starter_code='from typing import TypeGuard, List\n\ndef is_int_list(items):\n    return all(isinstance(x, int) for x in items)',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['is_int_list']\n    sig = inspect.signature(fn)\n    assert 'TypeGuard' in str(sig.return_annotation) or 'TypeGuard' in solution\n    return True",
        solution='from typing import TypeGuard, List\ndef is_int_list(items: List[object]) -> TypeGuard[List[int]]:\n    return all(isinstance(x, int) for x in items)',
        hints=['Return TypeGuard[List[int]] to narrow the type.']
    ))
    tasks.append(_task(
        'typing_051', "typing", 'hard',
        description='Write an Annotated type with multiple metadata annotations for a database column parameter.',
        starter_code="from typing import Annotated\n\ndef create_column(name, required=True, max_length=255):\n    return {'name': name, 'required': required, 'max_length': max_length}",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['create_column']\n    sig = inspect.signature(fn)\n    assert sig.parameters['name'].annotation is not inspect.Parameter.empty, 'name has no annotation'\n    assert sig.parameters['required'].annotation is not inspect.Parameter.empty, 'required has no annotation'\n    assert sig.parameters['max_length'].annotation is not inspect.Parameter.empty, 'max_length has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Annotated\ndef create_column(name: Annotated[str, 'column name', 'non-empty'], required: Annotated[bool, 'whether required'] = True, max_length: Annotated[int, 'max chars'] = 255) -> dict:\n    return {'name': name, 'required': required, 'max_length': max_length}",
        hints=['Use Annotated with multiple metadata arguments for each parameter.']
    ))
    tasks.append(_task(
        'typing_052', "typing", 'hard',
        description='Write a generic dataclass using TypeVar for its value field.',
        starter_code="from dataclasses import dataclass\nfrom typing import TypeVar\nT = TypeVar('T')\n\n@dataclass\nclass Wrapper:\n    value = None\n    label = ''",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    cls = mod['Wrapper']\n    assert hasattr(cls, '__dataclass_fields__'), 'Not a dataclass'\n    assert 'value' in cls.__dataclass_fields__\n    return True",
        solution="from dataclasses import dataclass\nfrom typing import TypeVar, Generic\nT = TypeVar('T')\n\n@dataclass\nclass Wrapper(Generic[T]):\n    value: T\n    label: str = ''",
        hints=['Use Generic[T] and annotate value: T, label: str.']
    ))
    tasks.append(_task(
        'typing_053', "typing", 'hard',
        description='Annotate this class with ClassVar[Final[float]] constants and a function that returns them.',
        starter_code="class Constants:\n    PI = 3.14159\n    E = 2.71828\n\ndef get_constants():\n    return {'pi': Constants.PI, 'e': Constants.E}",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['get_constants']\n    sig = inspect.signature(fn)\n    assert sig.return_annotation is not inspect.Parameter.empty\n    return True",
        solution="from typing import Final, ClassVar\nclass Constants:\n    PI: ClassVar[Final[float]] = 3.14159\n    E: ClassVar[Final[float]] = 2.71828\n\ndef get_constants() -> dict[str, float]:\n    return {'pi': Constants.PI, 'e': Constants.E}",
        hints=['Use ClassVar[Final[float]] for the constants.']
    ))
    tasks.append(_task(
        'typing_054', "typing", 'hard',
        description='Write a function that uses Concatenate to add a context dict parameter to a callable.',
        starter_code="from typing import Callable, TypeVar, ParamSpec, Concatenate\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef with_context(func):\n    def wrapper(ctx, *args, **kwargs):\n        ctx['calls'] = ctx.get('calls', 0) + 1\n        return func(*args, **kwargs)\n    return wrapper",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['with_context']\n    sig = inspect.signature(fn)\n    ann = sig.parameters['func'].annotation\n    assert ann is not inspect.Parameter.empty\n    return True",
        solution="from typing import Callable, TypeVar, ParamSpec, Concatenate, Dict, Any\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef with_context(func: Callable[P, R]) -> Callable[Concatenate[Dict[str, Any], P], R]:\n    def wrapper(ctx: Dict[str, Any], *args: P.args, **kwargs: P.kwargs) -> R:\n        ctx['calls'] = ctx.get('calls', 0) + 1\n        return func(*args, **kwargs)\n    return wrapper",
        hints=['Use Concatenate[Dict[str, Any], P] for the return type.']
    ))
    tasks.append(_task(
        'typing_055', "typing", 'hard',
        description='Annotate this function that returns a Callable which itself returns a Callable (curried function).',
        starter_code='def curried_add(a):\n    def inner(b):\n        return a + b\n    return inner',
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['curried_add']\n    sig = inspect.signature(fn)\n    assert sig.parameters['a'].annotation is not inspect.Parameter.empty, 'a has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution='from typing import Callable\ndef curried_add(a: int) -> Callable[[int], int]:\n    def inner(b: int) -> int:\n        return a + b\n    return inner',
        hints=['Return type is Callable[[int], int].']
    ))
    tasks.append(_task(
        'typing_056', "typing", 'expert',
        description='Write a generic TreeNode class with a covariant TypeVar for its value.',
        starter_code="from typing import TypeVar, Generic\nT = TypeVar('T')\n\nclass TreeNode:\n    def __init__(self, value, children=None):\n        self.value = value\n        self.children = children or []\n    def add_child(self, child):\n        self.children.append(child)\n    def get_values(self):\n        yield self.value\n        for child in self.children:\n            yield from child.get_values()",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    cls = mod['TreeNode']\n    assert 'covariant' in solution.lower() or 'TypeVar' in solution\n    return True",
        solution="from typing import TypeVar, Generic, List, Iterator\nT_co = TypeVar('T_co', covariant=True)\n\nclass TreeNode(Generic[T_co]):\n    def __init__(self, value: T_co, children: 'List[TreeNode[T_co]] | None' = None) -> None:\n        self.value = value\n        self.children = children or []\n    def add_child(self, child: 'TreeNode[T_co]') -> None:\n        self.children.append(child)\n    def get_values(self) -> Iterator[T_co]:\n        yield self.value\n        for child in self.children:\n            yield from child.get_values()",
        hints=["Use TypeVar('T_co', covariant=True) for the type parameter."]
    ))
    tasks.append(_task(
        'typing_057', "typing", 'expert',
        description='Write a Descriptor protocol with typed __get__ and __set__ methods, and a Field class implementing it.',
        starter_code="from typing import Protocol, Any, TypeVar\nT = TypeVar('T')\n\nclass Descriptor(Protocol):\n    pass\n\nclass Field:\n    def __init__(self, name, default=None):\n        self.name = name\n        self.default = default\n    def __get__(self, obj, objtype=None):\n        if obj is None:\n            return self\n        return getattr(obj, f'_{self.name}', self.default)\n    def __set__(self, obj, value):\n        setattr(obj, f'_{self.name}', value)",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    cls = mod['Field']\n    assert '__get__' in dir(cls)\n    assert '__set__' in dir(cls)\n    return True",
        solution="from typing import Protocol, Any, TypeVar\nT = TypeVar('T')\n\nclass Descriptor(Protocol[T]):\n    def __get__(self, obj: Any, objtype: type) -> T: ...\n    def __set__(self, obj: Any, value: T) -> None: ...\n\nclass Field:\n    def __init__(self, name: str, default: Any = None) -> None:\n        self.name = name\n        self.default = default\n    def __get__(self, obj: Any, objtype: type = None) -> Any:\n        if obj is None:\n            return self\n        return getattr(obj, f'_{self.name}', self.default)\n    def __set__(self, obj: Any, value: Any) -> None:\n        setattr(obj, f'_{self.name}', value)",
        hints=['Define __get__ and __set__ in the Protocol with proper type annotations.']
    ))
    tasks.append(_task(
        'typing_058', "typing", 'expert',
        description='Write a function that uses ParamSpec to forward the signature of a callback and adds a retry mechanism.',
        starter_code="from typing import TypeVar, Callable, ParamSpec\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef with_retry(func, max_retries=3):\n    def wrapper(*args, **kwargs):\n        for i in range(max_retries):\n            try:\n                return func(*args, **kwargs)\n            except Exception:\n                if i == max_retries - 1:\n                    raise\n    return wrapper",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['with_retry']\n    sig = inspect.signature(fn)\n    assert sig.parameters['func'].annotation is not inspect.Parameter.empty\n    assert sig.return_annotation is not inspect.Parameter.empty\n    return True",
        solution="from typing import TypeVar, Callable, ParamSpec\nP = ParamSpec('P')\nR = TypeVar('R')\n\ndef with_retry(func: Callable[P, R], max_retries: int = 3) -> Callable[P, R]:\n    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:\n        for i in range(max_retries):\n            try:\n                return func(*args, **kwargs)\n            except Exception:\n                if i == max_retries - 1:\n                    raise\n    return wrapper",
        hints=['Use Callable[P, R] for input and Callable[P, R] for return.']
    ))
    tasks.append(_task(
        'typing_059', "typing", 'expert',
        description='Annotate a Visitor-style evaluate function using Union for node types with isinstance narrowing.',
        starter_code="class Node:\n    pass\n\nclass NumberNode(Node):\n    def __init__(self, value):\n        self.value = value\n\nclass BinaryNode(Node):\n    def __init__(self, op, left, right):\n        self.op = op\n        self.left = left\n        self.right = right\n\ndef evaluate(node):\n    if isinstance(node, NumberNode):\n        return node.value\n    elif isinstance(node, BinaryNode):\n        left = evaluate(node.left)\n        right = evaluate(node.right)\n        if node.op == '+':\n            return left + right\n        elif node.op == '*':\n            return left * right",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['evaluate']\n    sig = inspect.signature(fn)\n    assert sig.parameters['node'].annotation is not inspect.Parameter.empty\n    assert sig.return_annotation is not inspect.Parameter.empty\n    return True",
        solution="from typing import Union\nclass Node:\n    pass\n\nclass NumberNode(Node):\n    def __init__(self, value: int) -> None:\n        self.value = value\n\nclass BinaryNode(Node):\n    def __init__(self, op: str, left: Node, right: Node) -> None:\n        self.op = op\n        self.left = left\n        self.right = right\n\ndef evaluate(node: Union[NumberNode, BinaryNode]) -> int:\n    if isinstance(node, NumberNode):\n        return node.value\n    elif isinstance(node, BinaryNode):\n        left = evaluate(node.left)  # type: ignore\n        right = evaluate(node.right)  # type: ignore\n        if node.op == '+':\n            return left + right\n        elif node.op == '*':\n            return left * right\n        raise ValueError(f'Unknown op: {node.op}')\n    raise TypeError(f'Unknown node type: {type(node)}')",
        hints=['Use Union[NumberNode, BinaryNode] for the node parameter.']
    ))
    tasks.append(_task(
        'typing_060', "typing", 'expert',
        description='Write a constrained TypeVar for allowed color string literals and a function that uses it.',
        starter_code="from typing import TypeVar\n\n# Define a constrained TypeVar for allowed colors\ncolor_type = None\n\ndef set_color(element, color):\n    element['color'] = color",
        test_code="import inspect\ndef check():\n    mod = {}\n    exec(solution, mod)\n    fn = mod['set_color']\n    sig = inspect.signature(fn)\n    assert sig.parameters['element'].annotation is not inspect.Parameter.empty, 'element has no annotation'\n    assert sig.parameters['color'].annotation is not inspect.Parameter.empty, 'color has no annotation'\n    assert sig.return_annotation is not inspect.Parameter.empty, 'Missing return type'\n    return True",
        solution="from typing import Literal, TypeVar\nColorType = TypeVar('ColorType', Literal['red'], Literal['green'], Literal['blue'])\n\ndef set_color(element: dict, color: ColorType) -> None:\n    element['color'] = color",
        hints=['Use TypeVar with Literal constraints for the color parameter.']
    ))
    return tasks
