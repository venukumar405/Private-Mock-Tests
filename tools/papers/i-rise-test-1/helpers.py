def ml(l1, l2, h1="List-I", h2="List-II"):
    """Two-column match table, encoded as a marker the builder turns into HTML."""
    rows = []
    n = max(len(l1), len(l2))
    for i in range(n):
        a = l1[i] if i < len(l1) else ""
        b = l2[i] if i < len(l2) else ""
        rows.append(a + "\t" + b)
    return "\n[[TABLE]]" + h1 + "\t" + h2 + "\n" + "\n".join(rows) + "\n[[/TABLE]]\n"
