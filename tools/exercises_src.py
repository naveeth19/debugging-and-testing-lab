# Source of truth: (slug, title, problem, root_cause, lesson, buggy, fixed, test)
E = []
def ex(*a): E.append(a)

ex("mutable-default","Shared default list","`add_tag(tag)` should return a new list holding the tag when no list is given.",
"The default list is created once, when the function is defined, and reused by every call.","Use `None` as the sentinel for mutable defaults.",
'''def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
''','''def add_tag(tag, tags=None):
    tags = [] if tags is None else list(tags)
    tags.append(tag)
    return tags
''','''def test_calls_do_not_share_state():
    assert impl.add_tag("a") == ["a"]
    assert impl.add_tag("b") == ["b"]

def test_caller_list_is_not_modified():
    original = ["x"]
    assert impl.add_tag("y", original) == ["x", "y"]
    assert original == ["x"]
''')

ex("late-binding-closure","Closures capture variables","`multipliers(n)` returns n functions, where function i multiplies by i.",
"Each lambda looks up `i` when called, after the loop has finished.","Bind loop values as default arguments or use a factory.",
'''def multipliers(n):
    return [lambda x: x * i for i in range(n)]
''','''def multipliers(n):
    return [lambda x, factor=i: x * factor for i in range(n)]
''','''def test_each_function_keeps_its_factor():
    assert [f(10) for f in impl.multipliers(3)] == [0, 10, 20]

def test_zero_functions():
    assert impl.multipliers(0) == []
''')

ex("modify-while-iterating","Skipped elements","Remove every negative number from a list in place.",
"Removing during iteration shifts later items left, so the iterator skips one.","Build the result, then assign to a slice.",
'''def drop_negatives(values):
    for v in values:
        if v < 0:
            values.remove(v)
    return values
''','''def drop_negatives(values):
    values[:] = [v for v in values if v >= 0]
    return values
''','''def test_adjacent_negatives():
    assert impl.drop_negatives([-1, -2, 3, -4, -5]) == [3]

def test_updates_in_place():
    data = [1, -1]
    impl.drop_negatives(data)
    assert data == [1]
''')

ex("float-money","Money in binary floating point","Sum price strings and return an exact Decimal total.",
"0.1 and 0.2 have no exact binary representation, so the error accumulates.","Use `Decimal` constructed from strings for money.",
'''from decimal import Decimal

def total(prices):
    return Decimal(sum(float(p) for p in prices))
''','''from decimal import Decimal

def total(prices):
    return sum((Decimal(p) for p in prices), Decimal("0"))
''','''from decimal import Decimal

def test_exact_sum():
    assert impl.total(["0.10", "0.20"]) == Decimal("0.30")

def test_empty_is_zero():
    assert impl.total([]) == Decimal("0")
''')

ex("pagination-off-by-one","Wrong page window","Return page `page` (1-based) of `items`.",
"The offset treats a 1-based page number as 0-based, so page 1 skips the first window.","State the index base and test the first and last page.",
'''def paginate(items, page, size):
    start = page * size
    return items[start:start + size]
''','''def paginate(items, page, size):
    if page < 1 or size < 1:
        raise ValueError("page and size must be positive")
    start = (page - 1) * size
    return items[start:start + size]
''','''import pytest

def test_first_page():
    assert impl.paginate([1, 2, 3, 4, 5], 1, 2) == [1, 2]

def test_last_partial_page():
    assert impl.paginate([1, 2, 3, 4, 5], 3, 2) == [5]

def test_page_zero_rejected():
    with pytest.raises(ValueError):
        impl.paginate([1], 0, 2)
''')

ex("aliased-grid","Aliased rows","Create a rows x cols grid of zeros.",
"List multiplication repeats a reference to one inner list.","Create each row separately.",
'''def make_grid(rows, cols):
    return [[0] * cols] * rows
''','''def make_grid(rows, cols):
    return [[0] * cols for _ in range(rows)]
''','''def test_rows_are_independent():
    grid = impl.make_grid(2, 2)
    grid[0][0] = 1
    assert grid == [[1, 0], [0, 0]]

def test_no_rows():
    assert impl.make_grid(0, 3) == []
''')

ex("falsy-zero","Zero treated as missing","Return the configured retry count, defaulting to 3 only when unset.",
"`or` replaces every falsy value, including a deliberate 0.","Test for `None` explicitly.",
'''def retries(config):
    return config.get("retries") or 3
''','''def retries(config):
    value = config.get("retries")
    return 3 if value is None else value
''','''def test_zero_is_respected():
    assert impl.retries({"retries": 0}) == 0

def test_unset_uses_default():
    assert impl.retries({}) == 3
''')

ex("shallow-copy","Shallow copy of nested config","Return a copy of settings with one nested limit changed.",
"`dict.copy` duplicates only the top level; nested dicts stay shared.","Deep copy, or copy each level you modify.",
'''def with_limit(settings, limit):
    updated = settings.copy()
    updated["api"]["limit"] = limit
    return updated
''','''import copy

def with_limit(settings, limit):
    updated = copy.deepcopy(settings)
    updated["api"]["limit"] = limit
    return updated
''','''def test_original_unchanged():
    original = {"api": {"limit": 10}}
    assert impl.with_limit(original, 99)["api"]["limit"] == 99
    assert original["api"]["limit"] == 10
''')

ex("naive-datetime","Time zone ignored","Return the number of seconds between two ISO-8601 timestamps with offsets.",
"Dropping the offset compares local wall-clock readings from different zones.","Keep timestamps timezone-aware.",
'''from datetime import datetime

def seconds_between(start, end):
    a = datetime.fromisoformat(start).replace(tzinfo=None)
    b = datetime.fromisoformat(end).replace(tzinfo=None)
    return (b - a).total_seconds()
''','''from datetime import datetime

def seconds_between(start, end):
    a, b = datetime.fromisoformat(start), datetime.fromisoformat(end)
    return (b - a).total_seconds()
''','''def test_different_offsets_same_instant():
    assert impl.seconds_between("2026-01-01T10:00:00+05:30", "2026-01-01T04:30:00+00:00") == 0

def test_same_zone():
    assert impl.seconds_between("2026-01-01T00:00:00+00:00", "2026-01-01T00:01:00+00:00") == 60
''')

ex("swallowed-exception","Errors hidden as success","Load an integer setting; invalid text must raise ValueError.",
"A broad except turns corrupt input into a plausible value.","Catch only what you can handle.",
'''def load_int(text):
    try:
        return int(text)
    except Exception:
        return 0
''','''def load_int(text):
    return int(text)
''','''import pytest

def test_invalid_raises():
    with pytest.raises(ValueError):
        impl.load_int("ten")

def test_valid():
    assert impl.load_int("10") == 10
''')

ex("generator-exhaustion","Iterator consumed twice","Return (minimum, maximum) of any iterable.",
"The first pass exhausts a generator, leaving nothing for the second.","Materialise once, or compute in a single pass.",
'''def bounds(values):
    return min(values), max(values)
''','''def bounds(values):
    data = list(values)
    return min(data), max(data)
''','''def test_generator_input():
    assert impl.bounds(x for x in [3, 1, 2]) == (1, 3)

def test_list_input():
    assert impl.bounds([5]) == (5, 5)
''')

ex("race-condition","Lost updates","`Counter.add` must be correct when called from many threads.",
"Read, pause and write are not atomic; threads overwrite each other. The sleep widens the window so the bug reproduces reliably.","Guard read-modify-write with a lock.",
'''import time

class Counter:
    def __init__(self):
        self.value = 0

    def add(self):
        current = self.value
        time.sleep(0.001)
        self.value = current + 1
''','''import threading
import time

class Counter:
    def __init__(self):
        self.value = 0
        self._lock = threading.Lock()

    def add(self):
        with self._lock:
            current = self.value
            time.sleep(0.001)
            self.value = current + 1
''','''import threading

def test_concurrent_increments():
    counter = impl.Counter()
    threads = [threading.Thread(target=counter.add) for _ in range(50)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert counter.value == 50
''')

ex("sql-injection","Query built from user input","Return user ids whose name equals the argument.",
"String formatting lets input change the structure of the SQL.","Always pass values as query parameters.",
'''def find_users(db, name):
    query = f"SELECT id FROM users WHERE name = '{name}'"
    return [row[0] for row in db.execute(query)]
''','''def find_users(db, name):
    return [row[0] for row in db.execute("SELECT id FROM users WHERE name = ?", (name,))]
''','''import sqlite3
import pytest

@pytest.fixture
def db():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, name TEXT)")
    connection.executemany("INSERT INTO users VALUES (?, ?)", [(1, "asha"), (2, "O'Brien")])
    yield connection
    connection.close()

def test_injection_returns_nothing(db):
    assert impl.find_users(db, "x' OR '1'='1") == []

def test_apostrophe_in_name(db):
    assert impl.find_users(db, "O'Brien") == [2]
''')

ex("resource-leak","File left open on error","Read the first line as an integer and always close the file object.",
"`close` is skipped when parsing raises.","Use a context manager.",
'''def read_first_int(opener):
    handle = opener()
    value = int(handle.readline())
    handle.close()
    return value
''','''def read_first_int(opener):
    with opener() as handle:
        return int(handle.readline())
''','''import io
import pytest

def test_closed_after_parse_error():
    handle = io.StringIO("oops")
    with pytest.raises(ValueError):
        impl.read_first_int(lambda: handle)
    assert handle.closed

def test_reads_value():
    assert impl.read_first_int(lambda: io.StringIO("7\\n")) == 7
''')

ex("cache-key","Cache key ignores an input","Cache converted prices per (amount, currency).",
"The key omits currency, so one currency's result is served for another.","A cache key must include every input that affects the result.",
'''RATES = {"USD": 1, "INR": 80}

class Converter:
    def __init__(self):
        self.cache = {}

    def convert(self, amount, currency):
        if amount not in self.cache:
            self.cache[amount] = amount * RATES[currency]
        return self.cache[amount]
''','''RATES = {"USD": 1, "INR": 80}

class Converter:
    def __init__(self):
        self.cache = {}

    def convert(self, amount, currency):
        key = (amount, currency)
        if key not in self.cache:
            self.cache[key] = amount * RATES[currency]
        return self.cache[key]
''','''def test_currencies_are_cached_separately():
    converter = impl.Converter()
    assert converter.convert(2, "USD") == 2
    assert converter.convert(2, "INR") == 160
''')

ex("recursion-depth","Stack overflow on deep data","Return the depth of a linked chain of dicts: {'next': {...}}.",
"One stack frame per link exceeds Python's recursion limit.","Use iteration when depth is controlled by data.",
'''def depth(node):
    if node is None:
        return 0
    return 1 + depth(node.get("next"))
''','''def depth(node):
    count = 0
    while node is not None:
        count += 1
        node = node.get("next")
    return count
''','''def test_very_deep_chain():
    node = None
    for _ in range(20_000):
        node = {"next": node}
    assert impl.depth(node) == 20_000

def test_empty():
    assert impl.depth(None) == 0
''')

ex("quadratic-lookup","Hidden quadratic membership test","Return ids present in both collections, keeping the order of the first.",
"`in` on a list scans it each time. The test counts equality comparisons, so it does not depend on timing.","Use a set for repeated membership tests.",
'''def common(first, second):
    others = list(second)
    return [x for x in first if x in others]
''','''def common(first, second):
    others = set(second)
    return [x for x in first if x in others]
''','''class Id:
    comparisons = 0

    def __init__(self, n):
        self.n = n

    def __eq__(self, other):
        Id.comparisons += 1
        return self.n == other.n

    def __hash__(self):
        return self.n

def test_comparisons_grow_linearly():
    Id.comparisons = 0
    result = impl.common([Id(i) for i in range(500)], [Id(i) for i in range(500)])
    assert len(result) == 500
    assert Id.comparisons <= 1000

def test_order_preserved():
    assert impl.common([3, 1, 2], [2, 3]) == [3, 2]
''')

ex("string-sorting","Versions sorted as text","Sort version strings such as '1.10.0' numerically.",
"Text comparison puts '10' before '9'.","Compare parsed values, not their text.",
'''def sort_versions(versions):
    return sorted(versions)
''','''def sort_versions(versions):
    return sorted(versions, key=lambda v: tuple(int(p) for p in v.split(".")))
''','''def test_double_digit_component():
    assert impl.sort_versions(["1.10.0", "1.9.0"]) == ["1.9.0", "1.10.0"]

def test_major_version():
    assert impl.sort_versions(["10.0", "2.0"]) == ["2.0", "10.0"]
''')

ex("async-missing-await","Coroutine never awaited","Await all saves before reporting how many completed.",
"`create_task` schedules work; returning immediately reports before it runs.","Gather tasks and propagate their errors.",
'''import asyncio

async def save_all(items, save):
    done = []

    async def one(item):
        await save(item)
        done.append(item)

    for item in items:
        asyncio.create_task(one(item))
    return len(done)
''','''import asyncio

async def save_all(items, save):
    await asyncio.gather(*(save(item) for item in items))
    return len(items)
''','''import asyncio
import pytest

def test_all_saved_before_returning():
    saved = []

    async def save(item):
        await asyncio.sleep(0)
        saved.append(item)

    assert asyncio.run(impl.save_all([1, 2, 3], save)) == 3
    assert saved == [1, 2, 3]

def test_failure_propagates():
    async def save(item):
        raise OSError("disk full")

    with pytest.raises(OSError):
        asyncio.run(impl.save_all([1], save))
''')

ex("path-traversal","Escaping the upload directory","Resolve a file name inside base; reject anything that escapes it.",
"Joining unchecked input allows `..` and absolute paths.","Resolve first, then verify containment.",
'''from pathlib import Path

def safe_path(base, name):
    return Path(base) / name
''','''from pathlib import Path

def safe_path(base, name):
    root = Path(base).resolve()
    target = (root / name).resolve()
    if not target.is_relative_to(root):
        raise ValueError("path escapes base directory")
    return target
''','''import pytest

@pytest.mark.parametrize("name", ["../secret", "/etc/passwd", "a/../../b"])
def test_escape_rejected(tmp_path, name):
    with pytest.raises(ValueError):
        impl.safe_path(tmp_path, name)

def test_normal_file(tmp_path):
    assert impl.safe_path(tmp_path, "report.txt").name == "report.txt"
''')
