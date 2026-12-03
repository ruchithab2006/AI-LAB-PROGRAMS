
from itertools import product


def main():
    print("PROPOSITIONAL LOGIC")

    symbols = ['P', 'Q']
    entailment = True

    for p, q in product([True, False], repeat=2):

        kb = p and ((not p) or q)
        query = q

        print("P =", p, "Q =", q,
              "KB =", kb, "Query =", query)

        if kb and not query:
            entailment = False

    if entailment:
        print("\nKB entails the query.")
    else:
        print("\nKB does not entail the query.")


if __name__ == "__main__":
    main()
