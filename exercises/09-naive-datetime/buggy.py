from datetime import datetime

def seconds_between(start, end):
    a = datetime.fromisoformat(start).replace(tzinfo=None)
    b = datetime.fromisoformat(end).replace(tzinfo=None)
    return (b - a).total_seconds()
