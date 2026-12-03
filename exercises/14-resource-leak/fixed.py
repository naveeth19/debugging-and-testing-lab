def read_first_int(opener):
    with opener() as handle:
        return int(handle.readline())
