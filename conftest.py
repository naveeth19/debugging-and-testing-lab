"""Run each exercise's tests against fixed.py (default) or buggy.py."""

import importlib.util
from pathlib import Path

_choice = {"impl": "fixed"}


def pytest_addoption(parser):
    parser.addoption("--impl", choices=["fixed", "buggy"], default="fixed")


def pytest_configure(config):
    _choice["impl"] = config.getoption("--impl")


def load(test_file):
    path = Path(test_file).parent / f"{_choice['impl']}.py"
    name = f"{path.parent.name}_{path.stem}".replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
