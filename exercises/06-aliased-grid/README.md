# 06. Aliased rows

## Problem
Create a rows x cols grid of zeros.

## Buggy implementation
[buggy.py](buggy.py)
```python
def make_grid(rows, cols):
    return [[0] * cols] * rows
```

## Failing test
```bash
pytest exercises/06-aliased-grid --impl buggy
```

## Root cause
List multiplication repeats a reference to one inner list.

## Corrected implementation
[fixed.py](fixed.py)
```python
def make_grid(rows, cols):
    return [[0] * cols for _ in range(rows)]
```

## Verification
```bash
pytest exercises/06-aliased-grid
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Create each row separately.
