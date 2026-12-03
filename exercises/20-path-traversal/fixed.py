from pathlib import Path

def safe_path(base, name):
    root = Path(base).resolve()
    target = (root / name).resolve()
    if not target.is_relative_to(root):
        raise ValueError("path escapes base directory")
    return target
