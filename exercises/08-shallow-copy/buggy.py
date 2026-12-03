def with_limit(settings, limit):
    updated = settings.copy()
    updated["api"]["limit"] = limit
    return updated
