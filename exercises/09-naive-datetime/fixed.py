from datetime import datetime

def seconds_between(start, end):
    a, b = datetime.fromisoformat(start), datetime.fromisoformat(end)
    return (b - a).total_seconds()
