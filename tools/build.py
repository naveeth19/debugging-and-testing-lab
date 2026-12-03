"""Generate exercises/ from exercises_src.py, so every exercise has one layout."""

from pathlib import Path

from exercises_src import E

ROOT = Path(__file__).resolve().parent.parent
HEADER = "from conftest import load\n\nimpl = load(__file__)\n\n"

for number, (slug, title, problem, cause, lesson, buggy, fixed, test) in enumerate(E, 1):
    folder = ROOT / "exercises" / f"{number:02d}-{slug}"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "buggy.py").write_text(buggy)
    (folder / "fixed.py").write_text(fixed)
    (folder / f"test_{slug.replace('-', '_')}.py").write_text(HEADER + test)
    (folder / "README.md").write_text(
        f"# {number:02d}. {title}\n\n## Problem\n{problem}\n\n"
        f"## Buggy implementation\n[buggy.py](buggy.py)\n```python\n{buggy}```\n\n"
        f"## Failing test\n```bash\npytest exercises/{folder.name} --impl buggy\n```\n\n"
        f"## Root cause\n{cause}\n\n"
        f"## Corrected implementation\n[fixed.py](fixed.py)\n```python\n{fixed}```\n\n"
        f"## Verification\n```bash\npytest exercises/{folder.name}\n```\n"
        f"Recorded results: [../../reports/verification.md](../../reports/verification.md)\n\n"
        f"## Takeaway\n{lesson}\n"
    )
print(f"wrote {len(E)} exercises")
