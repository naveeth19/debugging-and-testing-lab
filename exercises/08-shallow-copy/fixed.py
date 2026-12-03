import copy

def with_limit(settings, limit):
    updated = copy.deepcopy(settings)
    updated["api"]["limit"] = limit
    return updated
