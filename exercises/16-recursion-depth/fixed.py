def depth(node):
    count = 0
    while node is not None:
        count += 1
        node = node.get("next")
    return count
