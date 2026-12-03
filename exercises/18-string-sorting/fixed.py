def sort_versions(versions):
    return sorted(versions, key=lambda v: tuple(int(p) for p in v.split(".")))
