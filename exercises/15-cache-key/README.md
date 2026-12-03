# 15. Cache key ignores an input

## Problem
Cache converted prices per (amount, currency).

## Buggy implementation
[buggy.py](buggy.py)
```python
RATES = {"USD": 1, "INR": 80}

class Converter:
    def __init__(self):
        self.cache = {}

    def convert(self, amount, currency):
        if amount not in self.cache:
            self.cache[amount] = amount * RATES[currency]
        return self.cache[amount]
```

## Failing test
```bash
pytest exercises/15-cache-key --impl buggy
```

## Root cause
The key omits currency, so one currency's result is served for another.

## Corrected implementation
[fixed.py](fixed.py)
```python
RATES = {"USD": 1, "INR": 80}

class Converter:
    def __init__(self):
        self.cache = {}

    def convert(self, amount, currency):
        key = (amount, currency)
        if key not in self.cache:
            self.cache[key] = amount * RATES[currency]
        return self.cache[key]
```

## Verification
```bash
pytest exercises/15-cache-key
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
A cache key must include every input that affects the result.
