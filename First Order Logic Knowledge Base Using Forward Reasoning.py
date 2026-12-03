
def main():
    facts = [
        ("Human", "Ram"),
        ("Human", "Sam")
    ]

    rules = [
        (("Human", "x"), ("Mortal", "x"))
    ]

    print("Initial Facts:", facts)

    changed = True

    while changed:
        changed = False

        for premise, conclusion in rules:
            for fact in facts[:]:

                if fact[0] == premise[0]:
                    new_fact = (
                        conclusion[0],
                        fact[1]
                    )

                    if new_fact not in facts:
                        facts.append(new_fact)
                        print("New Fact:", new_fact)
                        changed = True

    query = ("Mortal", "Ram")

    if query in facts:
        print("\nQuery Proved:", query)
    else:
        print("\nQuery Not Proved")


if __name__ == "__main__":
    main()
