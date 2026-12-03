
def unify(x, y, substitution=None):
    if substitution is None:
        substitution = {}

    if x == y:
        return substitution

    if isinstance(x, str) and x.islower():
        substitution[x] = y
        return substitution

    if isinstance(y, str) and y.islower():
        substitution[y] = x
        return substitution

    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y) or x[0] != y[0]:
            return None

        for a, b in zip(x[1:], y[1:]):
            substitution = unify(a, b, substitution)

            if substitution is None:
                return None

        return substitution

    return None


def main():
    p1 = ("Knows", "x", "John")
    p2 = ("Knows", "Mary", "y")

    result = unify(p1, p2)

    if result is not None:
        print("Unification successful")
        print("Substitution:", result)
    else:
        print("Unification failed")


if __name__ == "__main__":
    main()
