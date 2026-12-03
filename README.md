# debugging-and-testing-lab

Twenty reproducible defects, each with a failing test, root cause, fix and regression test.

## Problem statement
Fixing a bug well means reproducing it, explaining it and keeping it fixed.

## Features
Each folder in `exercises/` holds the problem description, `buggy.py`, tests, root cause, `fixed.py` and verification commands. The defects are written deliberately for practice; they are not taken from a production system.

## Technology
Python 3.10+ and pytest.

## Architecture
```mermaid
flowchart LR
    S[tools/exercises_src.py] -->|tools/build.py| E[exercises/NN-name]
    E -->|conftest --impl| T[pytest]
    T -->|tools/verify.py| R[reports/verification.md]
```
Edit `exercises_src.py` and rebuild; do not edit generated files.

## Installation
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## How to run and test
```bash
pytest                                              # all fixes pass
pytest --impl buggy                                 # reproduces the failures (expected to fail)
pytest exercises/12-race-condition --impl buggy     # one exercise
python tools/verify.py                              # prove fail-then-pass for all 20
```

## Exercises
- [01. Shared default list](exercises/01-mutable-default/README.md)
- [02. Closures capture variables](exercises/02-late-binding-closure/README.md)
- [03. Skipped elements](exercises/03-modify-while-iterating/README.md)
- [04. Money in binary floating point](exercises/04-float-money/README.md)
- [05. Wrong page window](exercises/05-pagination-off-by-one/README.md)
- [06. Aliased rows](exercises/06-aliased-grid/README.md)
- [07. Zero treated as missing](exercises/07-falsy-zero/README.md)
- [08. Shallow copy of nested config](exercises/08-shallow-copy/README.md)
- [09. Time zone ignored](exercises/09-naive-datetime/README.md)
- [10. Errors hidden as success](exercises/10-swallowed-exception/README.md)
- [11. Iterator consumed twice](exercises/11-generator-exhaustion/README.md)
- [12. Lost updates](exercises/12-race-condition/README.md)
- [13. Query built from user input](exercises/13-sql-injection/README.md)
- [14. File left open on error](exercises/14-resource-leak/README.md)
- [15. Cache key ignores an input](exercises/15-cache-key/README.md)
- [16. Stack overflow on deep data](exercises/16-recursion-depth/README.md)
- [17. Hidden quadratic membership test](exercises/17-quadratic-lookup/README.md)
- [18. Versions sorted as text](exercises/18-string-sorting/README.md)
- [19. Coroutine never awaited](exercises/19-async-missing-await/README.md)
- [20. Escaping the upload directory](exercises/20-path-traversal/README.md)

## Sample output
`python tools/verify.py` prints `20 of 20 verified.`; per-exercise results are in [reports/verification.md](reports/verification.md).

## Limitations
- Small, isolated defects; real incidents involve more code and less certainty.
- The race condition uses a sleep to make the interleaving reproducible.
- Python only. No C# examples yet.

## Future improvements
- C# exercises with xUnit
- Multi-file defects that require tracing across modules
- Property-based tests
