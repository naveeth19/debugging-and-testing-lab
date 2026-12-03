def drop_negatives(values):
    for v in values:
        if v < 0:
            values.remove(v)
    return values
