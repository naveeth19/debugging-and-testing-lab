def read_first_int(opener):
    handle = opener()
    value = int(handle.readline())
    handle.close()
    return value
