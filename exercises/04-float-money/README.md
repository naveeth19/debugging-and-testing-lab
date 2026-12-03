# 04. Money in binary floating point

## Problem
Sum price strings and return an exact Decimal total.

## Buggy implementation
[buggy.py](buggy.py)
```python
from decimal import Decimal

def total(prices):
    return Decimal(sum(float(p) for p in prices))
```

## Failing test
```bash
pytest exercises/04-float-money --impl buggy
```

## Root cause
0.1 and 0.2 have no exact binary representation, so the error accumulates.

## Corrected implementation
[fixed.py](fixed.py)
```python
from decimal import Decimal

def total(prices):
    return sum((Decimal(p) for p in prices), Decimal("0"))
```

## Verification
```bash
pytest exercises/04-float-money
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Use `Decimal` constructed from strings for money.
