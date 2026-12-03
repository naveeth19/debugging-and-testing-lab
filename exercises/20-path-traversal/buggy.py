from pathlib import Path

def safe_path(base, name):
    return Path(base) / name
