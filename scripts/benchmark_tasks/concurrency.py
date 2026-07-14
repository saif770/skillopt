import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ── Easy (001-008) ──────────────────────────────────────────────

    tasks.append(_task(
        "conc_001", "concurrency", "easy",
        "Write a function `count_in_threads(counts, n, increment)` that spawns `n` threads, each calling `increment(counts, i)` for their thread index `i`. Use `threading.Thread` and `.join()`. Return the list `counts`.",
        """
import threading

def count_in_threads(counts, n, increment):
    threads = []
    for i in range(n):
        t = threading.Thread(target=increment, args=(counts, i))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return counts

def increment(counts, idx):
    counts[idx] += 1

if __name__ == "__main__":
    counts = [0]*5
    result = count_in_threads(counts, 5, increment)
    assert result == [1]*5
""",
        """
import threading

def count_in_threads(counts, n, increment):
    threads = []
    for i in range(n):
        t = threading.Thread(target=increment, args=(counts, i))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return counts
""",
        ["Use `Thread.start()` then `.join()` in order."]
    ))

    tasks.append(_task(
        "conc_002", "concurrency", "easy",
        "Write a function `run_daemon_threads(n, store)` that spawns `n` daemon threads. Each thread appends its index to `store`. Join all and return `len(store)`.",
        """
import threading

def run_daemon_threads(n, store):
    def worker(i):
        store.append(i)
    threads = []
    for i in range(n):
        t = threading.Thread(target=worker, args=(i,), daemon=True)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return len(store)

if __name__ == "__main__":
    store = []
    assert run_daemon_threads(4, store) == 4
""",
        """
import threading

def run_daemon_threads(n, store):
    def worker(i):
        store.append(i)
    threads = []
    for i in range(n):
        t = threading.Thread(target=worker, args=(i,), daemon=True)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return len(store)
""",
        ["Pass `daemon=True` to the Thread constructor."]
    ))

    tasks.append(_task(
        "conc_003", "concurrency", "easy",
        "Write a function `safe_increment(shared, lock)` that atomically increments `shared['value']` by 1 using the given `threading.Lock`. Spawn 100 threads each calling this function. Return the final value.",
        """
import threading

def safe_increment(shared, lock):
    with lock:
        shared['value'] += 1

def run():
    shared = {'value': 0}
    lock = threading.Lock()
    threads = [threading.Thread(target=safe_increment, args=(shared, lock)) for _ in range(100)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return shared['value']

if __name__ == "__main__":
    assert run() == 100
""",
        """
import threading

def safe_increment(shared, lock):
    with lock:
        shared['value'] += 1
""",
        ["Use `with lock:` to protect the critical section."]
    ))

    tasks.append(_task(
        "conc_004", "concurrency", "easy",
        "Write a function `thread_safe_counter(n)` that creates a shared counter dict `{'value': 0}` and a `threading.Lock`, spawns `n` threads each incrementing counter['value'] by 1 under lock, joins all, and returns counter['value'].",
        """
import threading

def thread_safe_counter(n):
    counter = {'value': 0}
    lock = threading.Lock()
    def inc():
        with lock:
            counter['value'] += 1
    threads = [threading.Thread(target=inc) for _ in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter['value']

if __name__ == "__main__":
    assert thread_safe_counter(50) == 50
""",
        """
import threading

def thread_safe_counter(n):
    counter = {'value': 0}
    lock = threading.Lock()
    def inc():
        with lock:
            counter['value'] += 1
    threads = [threading.Thread(target=inc) for _ in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter['value']
""",
        []
    ))

    tasks.append(_task(
        "conc_005", "concurrency", "easy",
        "Write a function `run_tasks_in_pool(tasks, max_workers)` that uses `concurrent.futures.ThreadPoolExecutor` to run each callable in `tasks` and returns a list of results in submission order.",
        """
from concurrent.futures import ThreadPoolExecutor, as_completed

def run_tasks_in_pool(task_funcs, max_workers):
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(lambda f: f(), task_funcs))
    return results

if __name__ == "__main__":
    funcs = [lambda: i for i in range(5)]
    assert run_tasks_in_pool(funcs, 2) == [0, 1, 2, 3, 4]
""",
        """
from concurrent.futures import ThreadPoolExecutor

def run_tasks_in_pool(task_funcs, max_workers):
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(lambda f: f(), task_funcs))
    return results
""",
        ["Use `executor.map()` to preserve submission order."]
    ))

    tasks.append(_task(
        "conc_006", "concurrency", "easy",
        "Write a function `async_hello(n)` that creates `n` coroutines each sleeping 0.01s then returning their index. Gather all and return results as a list.",
        """
import asyncio

async def async_hello(n):
    async def worker(i):
        await asyncio.sleep(0.01)
        return i
    return await asyncio.gather(*[worker(i) for i in range(n)])

if __name__ == "__main__":
    result = asyncio.run(async_hello(3))
    assert result == [0, 1, 2]
""",
        """
import asyncio

async def async_hello(n):
    async def worker(i):
        await asyncio.sleep(0.01)
        return i
    return await asyncio.gather(*[worker(i) for i in range(n)])
""",
        ["Use `asyncio.gather()` to run coroutines concurrently."]
    ))

    tasks.append(_task(
        "conc_007", "concurrency", "easy",
        "Write a function `event_signal(ready, done)` that waits on `ready` event then sets `done` event. The function runs in a thread.",
        """
import threading

def event_signal(ready, done):
    ready.wait()
    done.set()

if __name__ == "__main__":
    ready = threading.Event()
    done = threading.Event()
    t = threading.Thread(target=event_signal, args=(ready, done))
    t.start()
    assert not done.is_set()
    ready.set()
    t.join(timeout=0.5)
    assert done.is_set()
""",
        """
import threading

def event_signal(ready, done):
    ready.wait()
    done.set()
""",
        ["Use `event.wait()` and `event.set()`."]
    ))

    tasks.append(_task(
        "conc_008", "concurrency", "easy",
        "Write a function `queue_collect(items)` that puts all items into a `queue.Queue`, then a collector thread reads until sentinel `None` is found. Return the collected list.",
        """
import queue
import threading

def queue_collect(items):
    q = queue.Queue()
    for item in items:
        q.put(item)
    q.put(None)
    collected = []
    def collect():
        while True:
            item = q.get()
            if item is None:
                break
            collected.append(item)
    t = threading.Thread(target=collect)
    t.start()
    t.join()
    return collected

if __name__ == "__main__":
    assert queue_collect([1, 2, 3]) == [1, 2, 3]
""",
        """
import queue
import threading

def queue_collect(items):
    q = queue.Queue()
    for item in items:
        q.put(item)
    q.put(None)
    collected = []
    def collect():
        while True:
            item = q.get()
            if item is None:
                break
            collected.append(item)
    t = threading.Thread(target=collect)
    t.start()
    t.join()
    return collected
""",
        ["Use `None` as sentinel to signal end of stream."]
    ))

    # ── Medium (009-028) ────────────────────────────────────────────

    tasks.append(_task(
        "conc_009", "concurrency", "medium",
        "Write a class `ReadWriteLock` with `read_lock()` and `write_lock()` context managers. Multiple readers can hold read_lock concurrently but writers get exclusive access.",
        """
import threading

class ReadWriteLock:
    def __init__(self):
        self._read_ready = threading.Condition(threading.Lock())
        self._readers = 0

    class _ReadLock:
        def __init__(self, rw):
            self._rw = rw
        def __enter__(self):
            with self._rw._read_ready:
                self._rw._readers += 1
        def __exit__(self, *a):
            with self._rw._read_ready:
                self._rw._readers -= 1
                if self._rw._readers == 0:
                    self._rw._read_ready.notify_all()

    class _WriteLock:
        def __init__(self, rw):
            self._rw = rw
        def __enter__(self):
            self._rw._read_ready.acquire()
            while self._rw._readers > 0:
                self._rw._read_ready.wait()
        def __exit__(self, *a):
            self._rw._read_ready.release()

    def read_lock(self):
        return self._ReadLock(self)

    def write_lock(self):
        return self._WriteLock(self)

if __name__ == "__main__":
    rw = ReadWriteLock()
    results = []
    def reader(i):
        with rw.read_lock():
            results.append(('r', i))
    def writer(i):
        with rw.write_lock():
            results.append(('w', i))
    threads = []
    for i in range(3):
        threads.append(threading.Thread(target=reader, args=(i,)))
        threads.append(threading.Thread(target=writer, args=(i,)))
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=1.0)
    assert len(results) == 6
""",
        """
import threading

class ReadWriteLock:
    def __init__(self):
        self._read_ready = threading.Condition(threading.Lock())
        self._readers = 0

    class _ReadLock:
        def __init__(self, rw):
            self._rw = rw
        def __enter__(self):
            with self._rw._read_ready:
                self._rw._readers += 1
        def __exit__(self, *a):
            with self._rw._read_ready:
                self._rw._readers -= 1
                if self._rw._readers == 0:
                    self._rw._read_ready.notify_all()

    class _WriteLock:
        def __init__(self, rw):
            self._rw = rw
        def __enter__(self):
            self._rw._read_ready.acquire()
            while self._rw._readers > 0:
                self._rw._read_ready.wait()
        def __exit__(self, *a):
            self._rw._read_ready.release()

    def read_lock(self):
        return self._ReadLock(self)

    def write_lock(self):
        return self._WriteLock(self)
""",
        ["Use a Condition to track active readers and block writers when readers > 0."]
    ))

    tasks.append(_task(
        "conc_010", "concurrency", "medium",
        "Write a function `producer_consumer(produce_count, buffer_size)` that implements producer-consumer using `threading.Condition`. Producer puts items 0..produce_count-1, consumer collects them. Return the collected list.",
        """
import threading

def producer_consumer(produce_count, buffer_size):
    buffer = []
    collected = []
    condition = threading.Condition()
    done = False

    def producer():
        nonlocal done
        for i in range(produce_count):
            with condition:
                while len(buffer) >= buffer_size:
                    condition.wait()
                buffer.append(i)
                condition.notify()
        with condition:
            done = True
            condition.notify()

    def consumer():
        nonlocal done
        while True:
            with condition:
                while not buffer and not done:
                    condition.wait()
                if not buffer and done:
                    break
                collected.append(buffer.pop(0))
                condition.notify()

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected

if __name__ == "__main__":
    result = producer_consumer(10, 3)
    assert result == list(range(10))
""",
        """
import threading

def producer_consumer(produce_count, buffer_size):
    buffer = []
    collected = []
    condition = threading.Condition()
    done = False

    def producer():
        nonlocal done
        for i in range(produce_count):
            with condition:
                while len(buffer) >= buffer_size:
                    condition.wait()
                buffer.append(i)
                condition.notify()
        with condition:
            done = True
            condition.notify()

    def consumer():
        nonlocal done
        while True:
            with condition:
                while not buffer and not done:
                    condition.wait()
                if not buffer and done:
                    break
                collected.append(buffer.pop(0))
                condition.notify()

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected
""",
        ["Use `condition.wait()` when buffer full/empty, `condition.notify()` after change."]
    ))

    tasks.append(_task(
        "conc_011", "concurrency", "medium",
        "Write a function `semaphore_limit(n, total)` that runs `total` tasks using a `threading.Semaphore(n)` to limit concurrency to at most `n` simultaneous tasks. Return the max concurrent count observed.",
        """
import threading
import time

def semaphore_limit(n, total):
    sem = threading.Semaphore(n)
    concurrent = [0]
    max_concurrent = [0]

    def task():
        with sem:
            concurrent[0] += 1
            if concurrent[0] > max_concurrent[0]:
                max_concurrent[0] = concurrent[0]
            time.sleep(0.01)
            concurrent[0] -= 1

    threads = [threading.Thread(target=task) for _ in range(total)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return max_concurrent[0]

if __name__ == "__main__":
    assert semaphore_limit(3, 10) <= 3
""",
        """
import threading
import time

def semaphore_limit(n, total):
    sem = threading.Semaphore(n)
    concurrent = [0]
    max_concurrent = [0]

    def task():
        with sem:
            concurrent[0] += 1
            if concurrent[0] > max_concurrent[0]:
                max_concurrent[0] = concurrent[0]
            time.sleep(0.01)
            concurrent[0] -= 1

    threads = [threading.Thread(target=task) for _ in range(total)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return max_concurrent[0]
""",
        ["Track concurrent count in a shared list, protect updates with the semaphore itself."]
    ))

    tasks.append(_task(
        "conc_012", "concurrency", "medium",
        "Write a function `barrier_sync(n)` that creates `n` threads and a `threading.Barrier(n)`. Each thread records the time it reaches the barrier. All threads should finish within 0.5s of each other.",
        """
import threading
import time

def barrier_sync(n):
    barrier = threading.Barrier(n)
    timestamps = [0.0] * n

    def worker(i):
        time.sleep(0.01 * (n - i))
        barrier.wait()
        timestamps[i] = time.monotonic()

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    t0 = time.monotonic()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    spread = max(timestamps) - min(timestamps)
    return spread < 0.5

if __name__ == "__main__":
    assert barrier_sync(5) is True
""",
        """
import threading
import time

def barrier_sync(n):
    barrier = threading.Barrier(n)
    timestamps = [0.0] * n

    def worker(i):
        time.sleep(0.01 * (n - i))
        barrier.wait()
        timestamps[i] = time.monotonic()

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    spread = max(timestamps) - min(timestamps)
    return spread < 0.5
""",
        ["`barrier.wait()` blocks until all `n` threads arrive."]
    ))

    tasks.append(_task(
        "conc_013", "concurrency", "medium",
        "Write a function `async_producer_consumer(produce_count)` using `asyncio.Queue`. Producer puts items, consumer collects them. Return the collected list.",
        """
import asyncio

async def async_producer_consumer(produce_count):
    queue = asyncio.Queue()
    collected = []

    async def producer():
        for i in range(produce_count):
            await queue.put(i)
        await queue.put(None)

    async def consumer():
        while True:
            item = await queue.get()
            if item is None:
                break
            collected.append(item)

    await asyncio.gather(producer(), consumer())
    return collected

if __name__ == "__main__":
    result = asyncio.run(async_producer_consumer(5))
    assert result == list(range(5))
""",
        """
import asyncio

async def async_producer_consumer(produce_count):
    queue = asyncio.Queue()
    collected = []

    async def producer():
        for i in range(produce_count):
            await queue.put(i)
        await queue.put(None)

    async def consumer():
        while True:
            item = await queue.get()
            if item is None:
                break
            collected.append(item)

    await asyncio.gather(producer(), consumer())
    return collected
""",
        ["Use `None` as sentinel, `asyncio.gather()` to run both concurrently."]
    ))

    tasks.append(_task(
        "conc_014", "concurrency", "medium",
        "Write a function `async_semaphore_limit(n, total)` that runs `total` async tasks with an `asyncio.Semaphore(n)` limiting concurrency. Return the max concurrent count.",
        """
import asyncio

async def async_semaphore_limit(n, total):
    sem = asyncio.Semaphore(n)
    concurrent = 0
    max_concurrent = 0
    lock = asyncio.Lock()

    async def task():
        nonlocal concurrent, max_concurrent
        async with sem:
            async with lock:
                concurrent += 1
                if concurrent > max_concurrent:
                    max_concurrent_local = concurrent
            await asyncio.sleep(0.01)
            async with lock:
                concurrent -= 1
        return max_concurrent_local if 'max_concurrent_local' in dir() else 0

    max_seen = 0
    async def tracked_task():
        nonlocal max_seen
        async with sem:
            nonlocal concurrent, max_concurrent
            async with lock:
                concurrent += 1
                if concurrent > max_seen:
                    max_seen = concurrent
            await asyncio.sleep(0.01)
            async with lock:
                concurrent -= 1

    await asyncio.gather(*[tracked_task() for _ in range(total)])
    return max_seen

if __name__ == "__main__":
    result = asyncio.run(async_semaphore_limit(3, 10))
    assert result <= 3
""",
        """
import asyncio

async def async_semaphore_limit(n, total):
    sem = asyncio.Semaphore(n)
    concurrent = 0
    max_seen = 0
    lock = asyncio.Lock()

    async def tracked_task():
        nonlocal concurrent, max_seen
        async with sem:
            async with lock:
                concurrent += 1
                if concurrent > max_seen:
                    max_seen = concurrent
            await asyncio.sleep(0.01)
            async with lock:
                concurrent -= 1

    await asyncio.gather(*[tracked_task() for _ in range(total)])
    return max_seen
""",
        ["Use `async with sem:` to acquire, `asyncio.Lock()` to protect counters."]
    ))

    tasks.append(_task(
        "conc_015", "concurrency", "medium",
        "Write a function `process_pool_map(func, items)` that uses `concurrent.futures.ProcessPoolExecutor` to apply `func` to each item and return results in order.",
        """
from concurrent.futures import ProcessPoolExecutor

def process_pool_map(func, items):
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(func, items))
    return results

if __name__ == "__main__":
    assert process_pool_map(lambda x: x * 2, [1, 2, 3]) == [2, 4, 6]
""",
        """
from concurrent.futures import ProcessPoolExecutor

def process_pool_map(func, items):
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(func, items))
    return results
""",
        ["Use `executor.map()` for ordered results."]
    ))

    tasks.append(_task(
        "conc_016", "concurrency", "medium",
        "Write a function `as_completed_results(futures_dict)` that takes a dict `{label: future}` and returns a list of `(label, result)` tuples in completion order using `concurrent.futures.as_completed`.",
        """
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

def as_completed_results(futures_dict):
    results = []
    with ThreadPoolExecutor() as executor:
        labelled = {label: executor.submit(lambda t: (t,), delay) for label, delay in futures_dict.items()}
        for future in as_completed(labelled):
            label = [k for k, v in labelled.items() if v is future][0]
            results.append((label, future.result()[0]))
    return results

if __name__ == "__main__":
    d = {'a': 0.02, 'b': 0.01, 'c': 0.03}
    result = as_completed_results(d)
    assert len(result) == 3
    assert result[0][0] == 'b'
""",
        """
from concurrent.futures import ThreadPoolExecutor, as_completed

def as_completed_results(futures_dict):
    results = []
    with ThreadPoolExecutor() as executor:
        labelled = {label: executor.submit(lambda t: (t,), delay) for label, delay in futures_dict.items()}
        for future in as_completed(labelled):
            label = [k for k, v in labelled.items() if v is future][0]
            results.append((label, future.result()[0]))
    return results
""",
        ["Use `as_completed()` to iterate futures in completion order, reverse-map label."]
    ))

    tasks.append(_task(
        "conc_017", "concurrency", "medium",
        "Write a function `thread_local_store(n)` that stores `threading.local()` data. Each thread writes its own value `i*10`. Return a dict mapping thread name to stored value.",
        """
import threading

def thread_local_store(n):
    local = threading.local()
    results = {}

    def worker(i):
        local.value = i * 10
        results[threading.current_thread().name] = local.value

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results

if __name__ == "__main__":
    r = thread_local_store(3)
    assert len(r) == 3
    for name, val in r.items():
        assert val % 10 == 0
""",
        """
import threading

def thread_local_store(n):
    local = threading.local()
    results = {}

    def worker(i):
        local.value = i * 10
        results[threading.current_thread().name] = local.value

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results
""",
        ["Assign attributes directly to `threading.local()` instance."]
    ))

    tasks.append(_task(
        "conc_018", "concurrency", "medium",
        "Write a function `fan_out_fan_in(items, worker_count)` that distributes items across `worker_count` threads, each processing its subset, then merges results. Return the merged sorted list.",
        """
import threading

def fan_out_fan_in(items, worker_count):
    chunks = [[] for _ in range(worker_count)]
    for i, item in enumerate(items):
        chunks[i % worker_count].append(item)

    results = [[] for _ in range(worker_count)]

    def worker(idx):
        results[idx] = sorted(chunks[idx])

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(worker_count)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    merged = []
    for r in results:
        merged.extend(r)
    return sorted(merged)

if __name__ == "__main__":
    assert fan_out_fan_in([5, 3, 1, 4, 2], 2) == [1, 2, 3, 4, 5]
""",
        """
import threading

def fan_out_fan_in(items, worker_count):
    chunks = [[] for _ in range(worker_count)]
    for i, item in enumerate(items):
        chunks[i % worker_count].append(item)

    results = [[] for _ in range(worker_count)]

    def worker(idx):
        results[idx] = sorted(chunks[idx])

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(worker_count)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    merged = []
    for r in results:
        merged.extend(r)
    return sorted(merged)
""",
        ["Chunk items round-robin, each thread sorts its chunk, merge after join."]
    ))

    tasks.append(_task(
        "conc_019", "concurrency", "medium",
        "Write a function `dining_philosophers(n, rounds)` that simulates the dining philosophers problem. Each philosopher picks up left fork then right fork, eats, then puts forks down. Use `threading.Lock` for each fork. Avoid deadlocks by ordering fork acquisition (lower index first). Return the eat count per philosopher.",
        """
import threading
import time

def dining_philosophers(n, rounds):
    forks = [threading.Lock() for _ in range(n)]
    eat_count = [0] * n

    def philosopher(i):
        left = i
        right = (i + 1) % n
        first, second = (left, right) if left < right else (right, left)
        for _ in range(rounds):
            forks[first].acquire()
            forks[second].acquire()
            eat_count[i] += 1
            forks[second].release()
            forks[first].release()

    threads = [threading.Thread(target=philosopher, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return eat_count

if __name__ == "__main__":
    counts = dining_philosophers(5, 10)
    assert sum(counts) == 50
""",
        """
import threading

def dining_philosophers(n, rounds):
    forks = [threading.Lock() for _ in range(n)]
    eat_count = [0] * n

    def philosopher(i):
        left = i
        right = (i + 1) % n
        first, second = (left, right) if left < right else (right, left)
        for _ in range(rounds):
            forks[first].acquire()
            forks[second].acquire()
            eat_count[i] += 1
            forks[second].release()
            forks[first].release()

    threads = [threading.Thread(target=philosopher, args=(i,)) for i in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return eat_count
""",
        ["Order forks by index to prevent circular wait deadlock."]
    ))

    tasks.append(_task(
        "conc_020", "concurrency", "medium",
        "Write a function `bounded_buffer(produce_count, buffer_size)` using `threading.Semaphore` and `threading.Lock`. Producer produces items, consumer consumes. Return collected items.",
        """
import threading

def bounded_buffer(produce_count, buffer_size):
    buffer = []
    collected = []
    not_full = threading.Semaphore(buffer_size)
    not_empty = threading.Semaphore(0)
    lock = threading.Lock()
    done = False

    def producer():
        nonlocal done
        for i in range(produce_count):
            not_full.acquire()
            with lock:
                buffer.append(i)
            not_empty.release()
        with lock:
            done = True
        not_empty.release()

    def consumer():
        nonlocal done
        while True:
            not_empty.acquire()
            with lock:
                if not buffer and done:
                    break
                if buffer:
                    collected.append(buffer.pop(0))
            not_full.release()

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected

if __name__ == "__main__":
    assert bounded_buffer(5, 2) == list(range(5))
""",
        """
import threading

def bounded_buffer(produce_count, buffer_size):
    buffer = []
    collected = []
    not_full = threading.Semaphore(buffer_size)
    not_empty = threading.Semaphore(0)
    lock = threading.Lock()
    done = False

    def producer():
        nonlocal done
        for i in range(produce_count):
            not_full.acquire()
            with lock:
                buffer.append(i)
            not_empty.release()
        with lock:
            done = True
        not_empty.release()

    def consumer():
        nonlocal done
        while True:
            not_empty.acquire()
            with lock:
                if not buffer and done:
                    break
                if buffer:
                    collected.append(buffer.pop(0))
            not_full.release()

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected
""",
        ["Use counting semaphores as signaling mechanism, Lock to protect buffer access."]
    ))

    tasks.append(_task(
        "conc_021", "concurrency", "medium",
        "Write a function `async_context_manager()` that uses `async with` to manage an async resource. Create an `AsyncResource` class with `async __aenter__` and `async __aexit__`. Use it to acquire and release, returning 'acquired' and 'released' in order.",
        """
import asyncio

class AsyncResource:
    def __init__(self):
        self.state = 'idle'
    async def __aenter__(self):
        self.state = 'acquired'
        return self
    async def __aexit__(self, *args):
        self.state = 'released'

async def async_context_manager():
    async with AsyncResource() as res:
        return res.state
    return res.state

if __name__ == "__main__":
    inside = asyncio.run(async_context_manager())
    assert inside == 'acquired'
""",
        """
import asyncio

class AsyncResource:
    def __init__(self):
        self.state = 'idle'
    async def __aenter__(self):
        self.state = 'acquired'
        return self
    async def __aexit__(self, *args):
        self.state = 'released'

async def async_context_manager():
    async with AsyncResource() as res:
        return res.state
""",
        ["Define `__aenter__` and `__aexit__` as async methods."]
    ))

    tasks.append(_task(
        "conc_022", "concurrency", "medium",
        "Write a function `async_task_group(n)` that uses `asyncio.TaskGroup` (Python 3.11+) to run `n` tasks concurrently. Each task returns its index. Return sorted results.",
        """
import asyncio

async def async_task_group(n):
    async def worker(i):
        await asyncio.sleep(0.01)
        return i

    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(worker(i)) for i in range(n)]

    return sorted([t.result() for t in tasks])

if __name__ == "__main__":
    result = asyncio.run(async_task_group(3))
    assert result == [0, 1, 2]
""",
        """
import asyncio

async def async_task_group(n):
    async def worker(i):
        await asyncio.sleep(0.01)
        return i

    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(worker(i)) for i in range(n)]

    return sorted([t.result() for t in tasks])
""",
        ["Use `async with asyncio.TaskGroup() as tg:` and `tg.create_task()`."]
    ))

    tasks.append(_task(
        "conc_023", "concurrency", "medium",
        "Write a function `thread_safe_queue_producer_consumer(items)` that uses `queue.Queue` with a producer thread feeding items and a consumer thread collecting them. Use a sentinel to stop consumer. Return collected list.",
        """
import queue
import threading

def thread_safe_queue_producer_consumer(items):
    q = queue.Queue()
    collected = []

    def producer():
        for item in items:
            q.put(item)
        q.put(None)

    def consumer():
        while True:
            item = q.get()
            if item is None:
                break
            collected.append(item)

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected

if __name__ == "__main__":
    assert thread_safe_queue_producer_consumer([1, 2, 3]) == [1, 2, 3]
""",
        """
import queue
import threading

def thread_safe_queue_producer_consumer(items):
    q = queue.Queue()
    collected = []

    def producer():
        for item in items:
            q.put(item)
        q.put(None)

    def consumer():
        while True:
            item = q.get()
            if item is None:
                break
            collected.append(item)

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected
""",
        []
    ))

    tasks.append(_task(
        "conc_024", "concurrency", "medium",
        "Write a function `async_rate_limiter(calls, rate)` that makes `calls` async calls with at most `rate` concurrent. Use `asyncio.Semaphore`. Return the count of completed calls.",
        """
import asyncio

async def async_rate_limiter(calls, rate):
    sem = asyncio.Semaphore(rate)
    completed = [0]
    lock = asyncio.Lock()

    async def call():
        async with sem:
            await asyncio.sleep(0.01)
            async with lock:
                completed[0] += 1

    await asyncio.gather(*[call() for _ in range(calls)])
    return completed[0]

if __name__ == "__main__":
    result = asyncio.run(async_rate_limiter(10, 3))
    assert result == 10
""",
        """
import asyncio

async def async_rate_limiter(calls, rate):
    sem = asyncio.Semaphore(rate)
    completed = [0]
    lock = asyncio.Lock()

    async def call():
        async with sem:
            await asyncio.sleep(0.01)
            async with lock:
                completed[0] += 1

    await asyncio.gather(*[call() for _ in range(calls)])
    return completed[0]
""",
        ["Wrap each coroutine with `async with sem:` to limit concurrency."]
    ))

    tasks.append(_task(
        "conc_025", "concurrency", "medium",
        "Write a function `worker_pool(tasks_list, max_workers)` using `concurrent.futures.ThreadPoolExecutor` with `as_completed`. Return results as list of `(index, result)` sorted by index.",
        """
from concurrent.futures import ThreadPoolExecutor, as_completed

def worker_pool(tasks_list, max_workers):
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_idx = {executor.submit(fn): i for i, fn in enumerate(tasks_list)}
        for future in as_completed(future_to_idx):
            idx = future_to_idx[future]
            results.append((idx, future.result()))
    return sorted(results, key=lambda x: x[0])

if __name__ == "__main__":
    funcs = [lambda: i * 2 for i in range(5)]
    result = worker_pool(funcs, 2)
    assert result == [(0, 0), (1, 2), (2, 4), (3, 6), (4, 8)]
""",
        """
from concurrent.futures import ThreadPoolExecutor, as_completed

def worker_pool(tasks_list, max_workers):
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_idx = {executor.submit(fn): i for i, fn in enumerate(tasks_list)}
        for future in as_completed(future_to_idx):
            idx = future_to_idx[future]
            results.append((idx, future.result()))
    return sorted(results, key=lambda x: x[0])
""",
        ["Map futures to indices, collect with `as_completed`, sort by index."]
    ))

    tasks.append(_task(
        "conc_026", "concurrency", "medium",
        "Write a function `async_gather_with_timeout(coros, timeout)` that gathers coroutines with a timeout. If any coroutine exceeds timeout, cancel it. Return list of results (None for cancelled).",
        """
import asyncio

async def async_gather_with_timeout(coros, timeout):
    async def with_timeout(coro, t):
        try:
            return await asyncio.wait_for(coro, timeout=t)
        except asyncio.TimeoutError:
            return None

    tasks = [with_timeout(c, timeout) for c in coros]
    return await asyncio.gather(*tasks)

if __name__ == "__main__":
    async def fast():
        await asyncio.sleep(0.01)
        return 'fast'
    async def slow():
        await asyncio.sleep(1.0)
        return 'slow'
    result = asyncio.run(async_gather_with_timeout([fast(), slow()], 0.1))
    assert result == ['fast', None]
""",
        """
import asyncio

async def async_gather_with_timeout(coros, timeout):
    async def with_timeout(coro, t):
        try:
            return await asyncio.wait_for(coro, timeout=t)
        except asyncio.TimeoutError:
            return None

    tasks = [with_timeout(c, timeout) for c in coros]
    return await asyncio.gather(*tasks)
""",
        ["Use `asyncio.wait_for()` inside each task, catch `TimeoutError`."]
    ))

    tasks.append(_task(
        "conc_027", "concurrency", "medium",
        "Write a function `condition_producer_consumer_multi(produce_count, buffer_size, consumers)` where multiple consumers compete for items. Return collected items from all consumers combined.",
        """
import threading

def condition_producer_consumer_multi(produce_count, buffer_size, consumers):
    buffer = []
    all_collected = [[] for _ in range(consumers)]
    condition = threading.Condition()
    done = False

    def producer():
        nonlocal done
        for i in range(produce_count):
            with condition:
                while len(buffer) >= buffer_size:
                    condition.wait()
                buffer.append(i)
                condition.notify_all()
        with condition:
            done = True
            condition.notify_all()

    def consumer(cid):
        nonlocal done
        while True:
            with condition:
                while not buffer and not done:
                    condition.wait()
                if not buffer and done:
                    break
                if buffer:
                    all_collected[cid].append(buffer.pop(0))
                condition.notify()

    threads = [threading.Thread(target=producer)]
    for i in range(consumers):
        threads.append(threading.Thread(target=consumer, args=(i,)))
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    combined = []
    for c in all_collected:
        combined.extend(c)
    return sorted(combined)

if __name__ == "__main__":
    result = condition_producer_consumer_multi(8, 3, 2)
    assert result == list(range(8))
""",
        """
import threading

def condition_producer_consumer_multi(produce_count, buffer_size, consumers):
    buffer = []
    all_collected = [[] for _ in range(consumers)]
    condition = threading.Condition()
    done = False

    def producer():
        nonlocal done
        for i in range(produce_count):
            with condition:
                while len(buffer) >= buffer_size:
                    condition.wait()
                buffer.append(i)
                condition.notify_all()
        with condition:
            done = True
            condition.notify_all()

    def consumer(cid):
        nonlocal done
        while True:
            with condition:
                while not buffer and not done:
                    condition.wait()
                if not buffer and done:
                    break
                if buffer:
                    all_collected[cid].append(buffer.pop(0))
                condition.notify()

    threads = [threading.Thread(target=producer)]
    for i in range(consumers):
        threads.append(threading.Thread(target=consumer, args=(i,)))
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    combined = []
    for c in all_collected:
        combined.extend(c)
    return sorted(combined)
""",
        ["Use `notify_all()` for multiple consumers, sort combined results."]
    ))

    tasks.append(_task(
        "conc_028", "concurrency", "medium",
        "Write a function `rlock_reentrant()` that uses `threading.RLock` to call a function that acquires the same lock twice (reentrant). Return True if no deadlock occurs.",
        """
import threading

def rlock_reentrant():
    lock = threading.RLock()
    results = []

    def outer():
        with lock:
            results.append('outer')
            inner()

    def inner():
        with lock:
            results.append('inner')

    t = threading.Thread(target=outer)
    t.start()
    t.join()
    return results == ['outer', 'inner']

if __name__ == "__main__":
    assert rlock_reentrant() is True
""",
        """
import threading

def rlock_reentrant():
    lock = threading.RLock()
    results = []

    def outer():
        with lock:
            results.append('outer')
            inner()

    def inner():
        with lock:
            results.append('inner')

    t = threading.Thread(target=outer)
    t.start()
    t.join()
    return results == ['outer', 'inner']
""",
        ["`RLock` allows the same thread to acquire it multiple times."]
    ))

    # ── Hard (029-038) ──────────────────────────────────────────────

    tasks.append(_task(
        "conc_029", "concurrency", "hard",
        "Write a class `AsyncRateLimiter` with `async def acquire()` and `async def release()`. It limits concurrent accesses to `max_rate` using `asyncio.Semaphore`. Also implement a token bucket with `tokens` refilling at `refill_rate` tokens/sec.",
        """
import asyncio
import time

class AsyncRateLimiter:
    def __init__(self, max_rate, refill_rate):
        self.max_rate = max_rate
        self.refill_rate = refill_rate
        self.sem = asyncio.Semaphore(max_rate)
        self.tokens = max_rate
        self.last_refill = time.monotonic()
        self.lock = asyncio.Lock()

    async def acquire(self):
        async with self.lock:
            now = time.monotonic()
            elapsed = now - self.last_refill
            self.tokens = min(self.max_rate, self.tokens + elapsed * self.refill_rate)
            self.last_refill = now
            if self.tokens < 1:
                wait = (1 - self.tokens) / self.refill_rate
                await asyncio.sleep(wait)
                self.tokens = 0
            else:
                self.tokens -= 1
        await self.sem.acquire()

    async def release(self):
        self.sem.release()

if __name__ == "__main__":
    async def test():
        limiter = AsyncRateLimiter(2, 10)
        results = []
        async def task(i):
            await limiter.acquire()
            results.append(i)
            await asyncio.sleep(0.01)
            await limiter.release()
        await asyncio.gather(*[task(i) for i in range(4)])
        assert len(results) == 4
    asyncio.run(test())
""",
        """
import asyncio
import time

class AsyncRateLimiter:
    def __init__(self, max_rate, refill_rate):
        self.max_rate = max_rate
        self.refill_rate = refill_rate
        self.sem = asyncio.Semaphore(max_rate)
        self.tokens = max_rate
        self.last_refill = time.monotonic()
        self.lock = asyncio.Lock()

    async def acquire(self):
        async with self.lock:
            now = time.monotonic()
            elapsed = now - self.last_refill
            self.tokens = min(self.max_rate, self.tokens + elapsed * self.refill_rate)
            self.last_refill = now
            if self.tokens < 1:
                wait = (1 - self.tokens) / self.refill_rate
                await asyncio.sleep(wait)
                self.tokens = 0
            else:
                self.tokens -= 1
        await self.sem.acquire()

    async def release(self):
        self.sem.release()
""",
        ["Refill tokens based on elapsed time, sleep if tokens exhausted."]
    ))

    tasks.append(_task(
        "conc_030", "concurrency", "hard",
        "Write a function `producer_consumer_bounded(capacity, items)` implementing a bounded buffer with `threading.Condition`. Producer blocks when full, consumer blocks when empty. Use only Condition (no Semaphores). Return collected items.",
        """
import threading

def producer_consumer_bounded(capacity, items):
    buffer = []
    collected = []
    condition = threading.Condition()
    done = False

    def producer():
        nonlocal done
        for item in items:
            with condition:
                while len(buffer) >= capacity:
                    condition.wait()
                buffer.append(item)
                condition.notify()
        with condition:
            done = True
            condition.notify()

    def consumer():
        nonlocal done
        while True:
            with condition:
                while not buffer and not done:
                    condition.wait()
                if not buffer and done:
                    break
                collected.append(buffer.pop(0))
                condition.notify()

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected

if __name__ == "__main__":
    assert producer_consumer_bounded(2, [1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
""",
        """
import threading

def producer_consumer_bounded(capacity, items):
    buffer = []
    collected = []
    condition = threading.Condition()
    done = False

    def producer():
        nonlocal done
        for item in items:
            with condition:
                while len(buffer) >= capacity:
                    condition.wait()
                buffer.append(item)
                condition.notify()
        with condition:
            done = True
            condition.notify()

    def consumer():
        nonlocal done
        while True:
            with condition:
                while not buffer and not done:
                    condition.wait()
                if not buffer and done:
                    break
                collected.append(buffer.pop(0))
                condition.notify()

    tp = threading.Thread(target=producer)
    tc = threading.Thread(target=consumer)
    tp.start()
    tc.start()
    tp.join()
    tc.join()
    return collected
""",
        ["Use `Condition` with `wait()`/`notify()` for both full and empty signals."]
    ))

    tasks.append(_task(
        "conc_031", "concurrency", "hard",
        "Write a function `async_worker_pool(workers, tasks_count)` that creates a fixed worker pool using `asyncio.Queue`. Workers pull tasks from queue, process them, and put results in a result queue. Return sorted results.",
        """
import asyncio

async def async_worker_pool(workers, tasks_count):
    task_queue = asyncio.Queue()
    result_queue = asyncio.Queue()

    async def worker():
        while True:
            item = await task_queue.get()
            if item is None:
                task_queue.task_done()
                break
            await asyncio.sleep(0.01)
            await result_queue.put(item * 2)
            task_queue.task_done()

    for i in range(tasks_count):
        await task_queue.put(i)

    ws = [asyncio.create_task(worker()) for _ in range(workers)]
    for _ in range(workers):
        await task_queue.put(None)
    await task_queue.join()

    results = []
    while not result_queue.empty():
        results.append(result_queue.get_nowait())
    return sorted(results)

if __name__ == "__main__":
    result = asyncio.run(async_worker_pool(3, 5))
    assert result == [0, 2, 4, 6, 8]
""",
        """
import asyncio

async def async_worker_pool(workers, tasks_count):
    task_queue = asyncio.Queue()
    result_queue = asyncio.Queue()

    async def worker():
        while True:
            item = await task_queue.get()
            if item is None:
                task_queue.task_done()
                break
            await asyncio.sleep(0.01)
            await result_queue.put(item * 2)
            task_queue.task_done()

    for i in range(tasks_count):
        await task_queue.put(i)

    ws = [asyncio.create_task(worker()) for _ in range(workers)]
    for _ in range(workers):
        await task_queue.put(None)
    await task_queue.join()

    results = []
    while not result_queue.empty():
        results.append(result_queue.get_nowait())
    return sorted(results)
""",
        ["Send `None` sentinels to stop workers, use `queue.join()` to wait."]
    ))

    tasks.append(_task(
        "conc_032", "concurrency", "hard",
        "Write a function `async_fan_out_fan_in(items, worker_count)` that fans out work across `worker_count` async workers, each processing a chunk. Return merged sorted results.",
        """
import asyncio

async def async_fan_out_fan_in(items, worker_count):
    chunks = [[] for _ in range(worker_count)]
    for i, item in enumerate(items):
        chunks[i % worker_count].append(item)

    async def process_chunk(chunk):
        await asyncio.sleep(0.01)
        return sorted(chunk)

    results = await asyncio.gather(*[process_chunk(c) for c in chunks])
    merged = []
    for r in results:
        merged.extend(r)
    return sorted(merged)

if __name__ == "__main__":
    result = asyncio.run(async_fan_out_fan_in([5, 3, 1, 4, 2], 2))
    assert result == [1, 2, 3, 4, 5]
""",
        """
import asyncio

async def async_fan_out_fan_in(items, worker_count):
    chunks = [[] for _ in range(worker_count)]
    for i, item in enumerate(items):
        chunks[i % worker_count].append(item)

    async def process_chunk(chunk):
        await asyncio.sleep(0.01)
        return sorted(chunk)

    results = await asyncio.gather(*[process_chunk(c) for c in chunks])
    merged = []
    for r in results:
        merged.extend(r)
    return sorted(merged)
""",
        ["Chunk items round-robin, process concurrently, merge and sort."]
    ))

    tasks.append(_task(
        "conc_033", "concurrency", "hard",
        "Write a function `thread_safe_lru_cache(func, maxsize)` that wraps a function with an LRU cache that is thread-safe using `threading.Lock`. Cache should evict oldest when full.",
        """
import threading
import collections

def thread_safe_lru_cache(func, maxsize):
    cache = collections.OrderedDict()
    lock = threading.Lock()
    call_count = [0]

    def wrapper(*args):
        with lock:
            if args in cache:
                cache.move_to_end(args)
                return cache[args]
        result = func(*args)
        with lock:
            if len(cache) >= maxsize:
                cache.popitem(last=False)
            cache[args] = result
        return result

    wrapper.cache_clear = lambda: cache.clear()
    return wrapper

if __name__ == "__main__":
    call_count = [0]
    def slow_fn(x):
        call_count[0] += 1
        return x * 2
    cached = thread_safe_lru_cache(slow_fn, 2)
    assert cached(1) == 2
    assert cached(2) == 4
    assert cached(1) == 2
    assert call_count[0] == 2
""",
        """
import threading
import collections

def thread_safe_lru_cache(func, maxsize):
    cache = collections.OrderedDict()
    lock = threading.Lock()

    def wrapper(*args):
        with lock:
            if args in cache:
                cache.move_to_end(args)
                return cache[args]
        result = func(*args)
        with lock:
            if len(cache) >= maxsize:
                cache.popitem(last=False)
            cache[args] = result
        return result

    wrapper.cache_clear = lambda: cache.clear()
    return wrapper
""",
        ["Use `OrderedDict` with `move_to_end()` and `popitem(last=False)` for LRU."]
    ))

    tasks.append(_task(
        "conc_034", "concurrency", "hard",
        "Write a function `multiprocessing_map(func, items)` using `multiprocessing.Pool` to map a function across items. Handle the case where func may raise exceptions by returning (index, result) or (index, exception).",
        """
from multiprocessing import Pool

def multiprocessing_map(func, items):
    with Pool() as pool:
        results = pool.map(func, items)
    return results

if __name__ == "__main__":
    assert multiprocessing_map(lambda x: x * 2, [1, 2, 3]) == [2, 4, 6]
""",
        """
from multiprocessing import Pool

def multiprocessing_map(func, items):
    with Pool() as pool:
        results = pool.map(func, items)
    return results
""",
        ["Use `Pool()` context manager and `pool.map()`."]
    ))

    tasks.append(_task(
        "conc_035", "concurrency", "hard",
        "Write a class `AsyncLock` using `asyncio.Lock` that supports `async with` and tracks lock acquisition count. Implement `acquire()`, `release()`, and property `count`.",
        """
import asyncio

class AsyncLock:
    def __init__(self):
        self._lock = asyncio.Lock()
        self._count = 0

    async def __aenter__(self):
        await self._lock.acquire()
        self._count += 1
        return self

    async def __aexit__(self, *args):
        self._lock.release()

    async def acquire(self):
        await self._lock.acquire()
        self._count += 1

    async def release(self):
        self._lock.release()

    @property
    def count(self):
        return self._count

if __name__ == "__main__":
    async def test():
        lock = AsyncLock()
        async with lock:
            assert lock.count == 1
        assert lock.count == 1
        await lock.acquire()
        assert lock.count == 2
        await lock.release()
        assert lock.count == 2
    asyncio.run(test())
""",
        """
import asyncio

class AsyncLock:
    def __init__(self):
        self._lock = asyncio.Lock()
        self._count = 0

    async def __aenter__(self):
        await self._lock.acquire()
        self._count += 1
        return self

    async def __aexit__(self, *args):
        self._lock.release()

    async def acquire(self):
        await self._lock.acquire()
        self._count += 1

    async def release(self):
        self._lock.release()

    @property
    def count(self):
        return self._count
""",
        ["Track count in `__aenter__`, delegate lock/unlock to internal `asyncio.Lock`."]
    ))

    tasks.append(_task(
        "conc_036", "concurrency", "hard",
        "Write a function `pipeline_stages(data, stages)` that runs a pipeline where each stage is a function applied to data from the previous stage using `concurrent.futures.ThreadPoolExecutor`. Stages run sequentially but use threading for each stage. Return final result.",
        """
from concurrent.futures import ThreadPoolExecutor

def pipeline_stages(data, stages):
    result = data
    for stage in stages:
        with ThreadPoolExecutor(max_workers=1) as executor:
            result = executor.submit(stage, result).result()
    return result

if __name__ == "__main__":
    stages = [
        lambda x: [i * 2 for i in x],
        lambda x: [i + 1 for i in x],
        lambda x: sum(x)
    ]
    assert pipeline_stages([1, 2, 3], stages) == 13
""",
        """
from concurrent.futures import ThreadPoolExecutor

def pipeline_stages(data, stages):
    result = data
    for stage in stages:
        with ThreadPoolExecutor(max_workers=1) as executor:
            result = executor.submit(stage, result).result()
    return result
""",
        ["Apply each stage sequentially via a single-thread executor."]
    ))

    tasks.append(_task(
        "conc_037", "concurrency", "hard",
        "Write a function `async_concurrent_requests(urls, max_concurrent)` that simulates async HTTP requests with `asyncio.Semaphore` limiting concurrency. Each 'request' sleeps 0.01s and returns the URL. Return results in order.",
        """
import asyncio

async def async_concurrent_requests(urls, max_concurrent):
    sem = asyncio.Semaphore(max_concurrent)

    async def fetch(url):
        async with sem:
            await asyncio.sleep(0.01)
            return url

    return await asyncio.gather(*[fetch(u) for u in urls])

if __name__ == "__main__":
    urls = ['a', 'b', 'c', 'd', 'e']
    result = asyncio.run(async_concurrent_requests(urls, 2))
    assert result == urls
""",
        """
import asyncio

async def async_concurrent_requests(urls, max_concurrent):
    sem = asyncio.Semaphore(max_concurrent)

    async def fetch(url):
        async with sem:
            await asyncio.sleep(0.01)
            return url

    return await asyncio.gather(*[fetch(u) for u in urls])
""",
        ["Use `asyncio.Semaphore` to cap concurrent fetches."]
    ))

    tasks.append(_task(
        "conc_038", "concurrency", "hard",
        "Write a function `async_event_coordination(n)` that coordinates `n` tasks using `asyncio.Event`. Task 0 sets the event after 0.01s, tasks 1..n-1 wait for it. Return list of completion order.",
        """
import asyncio

async def async_event_coordination(n):
    event = asyncio.Event()
    completion_order = []
    lock = asyncio.Lock()

    async def leader():
        await asyncio.sleep(0.01)
        async with lock:
            completion_order.append(0)
        event.set()

    async def follower(i):
        await event.wait()
        async with lock:
            completion_order.append(i)

    tasks = [asyncio.create_task(leader())]
    for i in range(1, n):
        tasks.append(asyncio.create_task(follower(i)))
    await asyncio.gather(*tasks)
    return completion_order

if __name__ == "__main__":
    result = asyncio.run(async_event_coordination(3))
    assert result[0] == 0
    assert set(result) == {0, 1, 2}
""",
        """
import asyncio

async def async_event_coordination(n):
    event = asyncio.Event()
    completion_order = []
    lock = asyncio.Lock()

    async def leader():
        await asyncio.sleep(0.01)
        async with lock:
            completion_order.append(0)
        event.set()

    async def follower(i):
        await event.wait()
        async with lock:
            completion_order.append(i)

    tasks = [asyncio.create_task(leader())]
    for i in range(1, n):
        tasks.append(asyncio.create_task(follower(i)))
    await asyncio.gather(*tasks)
    return completion_order
""",
        ["Use `event.set()` in leader, `event.wait()` in followers."]
    ))

    # ── Expert (039-040) ────────────────────────────────────────────

    tasks.append(_task(
        "conc_039", "concurrency", "expert",
        "Write a class `AsyncWorkerPool` that manages a fixed-size async worker pool. It should accept tasks via `submit(fn, *args)`, limit concurrency to `max_workers`, and support `shutdown(wait=True)`. Use `asyncio.Queue` internally.",
        """
import asyncio

class AsyncWorkerPool:
    def __init__(self, max_workers):
        self.max_workers = max_workers
        self.task_queue = asyncio.Queue()
        self.workers = []
        self.results = {}
        self._counter = 0
        self._lock = asyncio.Lock()

    async def start(self):
        for _ in range(self.max_workers):
            w = asyncio.create_task(self._worker())
            self.workers.append(w)

    async def _worker(self):
        while True:
            task_id, fn, args = await self.task_queue.get()
            if fn is None:
                self.task_queue.task_done()
                break
            result = fn(*args)
            if asyncio.iscoroutine(result):
                result = await result
            async with self._lock:
                self.results[task_id] = result
            self.task_queue.task_done()

    async def submit(self, fn, *args):
        async with self._counter_lock():
            self._counter += 1
            task_id = self._counter
        await self.task_queue.put((task_id, fn, args))
        return task_id

    def _counter_lock(self):
        return self._lock

    async def get_result(self, task_id):
        while True:
            async with self._lock:
                if task_id in self.results:
                    return self.results[task_id]
            await asyncio.sleep(0.001)

    async def shutdown(self, wait=True):
        for _ in range(self.max_workers):
            await self.task_queue.put((None, None, None))
        if wait:
            await asyncio.gather(*self.workers)

if __name__ == "__main__":
    async def test():
        pool = AsyncWorkerPool(2)
        await pool.start()
        t1 = await pool.submit(lambda: 1 + 1)
        t2 = await pool.submit(lambda: 2 + 2)
        r1 = await pool.get_result(t1)
        r2 = await pool.get_result(t2)
        assert r1 == 2
        assert r2 == 4
        await pool.shutdown()
    asyncio.run(test())
""",
        """
import asyncio

class AsyncWorkerPool:
    def __init__(self, max_workers):
        self.max_workers = max_workers
        self.task_queue = asyncio.Queue()
        self.workers = []
        self.results = {}
        self._counter = 0
        self._lock = asyncio.Lock()

    async def start(self):
        for _ in range(self.max_workers):
            w = asyncio.create_task(self._worker())
            self.workers.append(w)

    async def _worker(self):
        while True:
            task_id, fn, args = await self.task_queue.get()
            if fn is None:
                self.task_queue.task_done()
                break
            result = fn(*args)
            if asyncio.iscoroutine(result):
                result = await result
            async with self._lock:
                self.results[task_id] = result
            self.task_queue.task_done()

    async def submit(self, fn, *args):
        async with self._lock:
            self._counter += 1
            task_id = self._counter
        await self.task_queue.put((task_id, fn, args))
        return task_id

    async def get_result(self, task_id):
        while True:
            async with self._lock:
                if task_id in self.results:
                    return self.results[task_id]
            await asyncio.sleep(0.001)

    async def shutdown(self, wait=True):
        for _ in range(self.max_workers):
            await self.task_queue.put((None, None, None))
        if wait:
            await asyncio.gather(*self.workers)
""",
        ["Use Queue to dispatch tasks, Lock to protect shared results dict."]
    ))

    tasks.append(_task(
        "conc_040", "concurrency", "expert",
        "Write a function `async_circuit_breaker(calls, failure_threshold, recovery_time)` that implements the circuit breaker pattern. After `failure_threshold` consecutive failures, circuit opens and rejects calls for `recovery_time` seconds. Return list of results (or 'rejected').",
        """
import asyncio
import time

class CircuitBreaker:
    def __init__(self, failure_threshold, recovery_time):
        self.failure_threshold = failure_threshold
        self.recovery_time = recovery_time
        self.failure_count = 0
        self.state = 'closed'
        self.last_failure_time = 0
        self.lock = asyncio.Lock()

    async def call(self, func, *args):
        async with self.lock:
            if self.state == 'open':
                if time.monotonic() - self.last_failure_time >= self.recovery_time:
                    self.state = 'half-open'
                else:
                    return 'rejected'

        try:
            result = func(*args)
            if asyncio.iscoroutine(result):
                result = await result
            async with self.lock:
                self.failure_count = 0
                self.state = 'closed'
            return result
        except Exception:
            async with self.lock:
                self.failure_count += 1
                self.last_failure_time = time.monotonic()
                if self.failure_count >= self.failure_threshold:
                    self.state = 'open'
            raise

async def async_circuit_breaker(calls, failure_threshold, recovery_time):
    cb = CircuitBreaker(failure_threshold, recovery_time)
    results = []

    def flaky_func():
        raise ValueError("fail")

    def ok_func():
        return "ok"

    for i, call_type in enumerate(calls):
        try:
            if call_type == 'fail':
                r = await cb.call(flaky_func)
            else:
                r = await cb.call(ok_func)
            results.append(r)
        except ValueError:
            results.append('error')
    return results

if __name__ == "__main__":
    calls = ['fail', 'fail', 'fail', 'ok', 'ok']
    result = asyncio.run(async_circuit_breaker(calls, 3, 0.1))
    assert result.count('rejected') >= 1
""",
        """
import asyncio
import time

class CircuitBreaker:
    def __init__(self, failure_threshold, recovery_time):
        self.failure_threshold = failure_threshold
        self.recovery_time = recovery_time
        self.failure_count = 0
        self.state = 'closed'
        self.last_failure_time = 0
        self.lock = asyncio.Lock()

    async def call(self, func, *args):
        async with self.lock:
            if self.state == 'open':
                if time.monotonic() - self.last_failure_time >= self.recovery_time:
                    self.state = 'half-open'
                else:
                    return 'rejected'

        try:
            result = func(*args)
            if asyncio.iscoroutine(result):
                result = await result
            async with self.lock:
                self.failure_count = 0
                self.state = 'closed'
            return result
        except Exception:
            async with self.lock:
                self.failure_count += 1
                self.last_failure_time = time.monotonic()
                if self.failure_count >= self.failure_threshold:
                    self.state = 'open'
            raise

async def async_circuit_breaker(calls, failure_threshold, recovery_time):
    cb = CircuitBreaker(failure_threshold, recovery_time)
    results = []

    def flaky_func():
        raise ValueError("fail")

    def ok_func():
        return "ok"

    for i, call_type in enumerate(calls):
        try:
            if call_type == 'fail':
                r = await cb.call(flaky_func)
            else:
                r = await cb.call(ok_func)
            results.append(r)
        except ValueError:
            results.append('error')
    return results
""",
        ["Track failure count, transition state between closed/open/half-open."]
    ))

    return tasks
