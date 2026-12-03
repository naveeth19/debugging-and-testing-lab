# 19. Coroutine never awaited

## Problem
Await all saves before reporting how many completed.

## Buggy implementation
[buggy.py](buggy.py)
```python
import asyncio

async def save_all(items, save):
    done = []

    async def one(item):
        await save(item)
        done.append(item)

    for item in items:
        asyncio.create_task(one(item))
    return len(done)
```

## Failing test
```bash
pytest exercises/19-async-missing-await --impl buggy
```

## Root cause
`create_task` schedules work; returning immediately reports before it runs.

## Corrected implementation
[fixed.py](fixed.py)
```python
import asyncio

async def save_all(items, save):
    await asyncio.gather(*(save(item) for item in items))
    return len(items)
```

## Verification
```bash
pytest exercises/19-async-missing-await
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Gather tasks and propagate their errors.
