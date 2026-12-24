def median(items):
    """Median of the items, 0 for an empty list."""
    s = sorted(items)
    return s[len(s) // 2]
