
def resolve(c1, c2):
    for literal in c1:
        opposite = literal[1:] if literal.startswith("~") else "~" + literal

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})
            return new_clause

    return None


def main():
    clauses = [
        {"P"},
        {"~P", "Q"},
        {"~Q"}
    ]

    print("Initial Clauses:")
    for clause in clauses:
        print(clause)

    new_clauses = []

    for i in range(len(clauses)):
        for j in range(i + 1, len(clauses)):
            result = resolve(clauses[i], clauses[j])

            if result is not None:
                print("Resolvent:", result)

                if not result:
                    print("\nEmpty clause obtained.")
                    print("Query is PROVED by Resolution.")
                    return

                if result not in clauses and result not in new_clauses:
                    new_clauses.append(result)

    print("\nQuery not proved in this resolution pass.")


if __name__ == "__main__":
    main()
