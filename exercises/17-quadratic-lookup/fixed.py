def common(first, second):
    others = set(second)
    return [x for x in first if x in others]
