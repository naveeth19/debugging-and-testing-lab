def drop_negatives(values):
    values[:] = [v for v in values if v >= 0]
    return values
