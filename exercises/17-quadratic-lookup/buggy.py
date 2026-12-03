def common(first, second):
    others = list(second)
    return [x for x in first if x in others]
