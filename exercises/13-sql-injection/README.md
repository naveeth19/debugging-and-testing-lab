# 13. Query built from user input

## Problem
Return user ids whose name equals the argument.

## Buggy implementation
[buggy.py](buggy.py)
```python
def find_users(db, name):
    query = f"SELECT id FROM users WHERE name = '{name}'"
    return [row[0] for row in db.execute(query)]
```

## Failing test
```bash
pytest exercises/13-sql-injection --impl buggy
```

## Root cause
String formatting lets input change the structure of the SQL.

## Corrected implementation
[fixed.py](fixed.py)
```python
def find_users(db, name):
    return [row[0] for row in db.execute("SELECT id FROM users WHERE name = ?", (name,))]
```

## Verification
```bash
pytest exercises/13-sql-injection
```
Recorded results: [../../reports/verification.md](../../reports/verification.md)

## Takeaway
Always pass values as query parameters.
