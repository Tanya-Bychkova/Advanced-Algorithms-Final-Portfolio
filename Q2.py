"""Question 2. Find the value paired with a key using binary search."""


def fun(pairs, k):
    # Each entry is [integer key, value]. The keys are already in increasing order, so the function can search the list exactly as it was supplied.
    left = 0
    right = len(pairs) - 1


    # The remaining interval is empty. None represents an unsuccessful search.
    return None


if __name__ == "__main__":
    elements = [[5, "B"], [8, "O"], [14, "Si"], [16, "S"], [19, "K"],
                [29, "Cu"], [47, "Ag"], [72, "Hf"], [92, "U"]]
    # The second example searches between two neighbouring keys.
    for wanted in [14, 15]:
        print("Key", wanted, "->", fun(elements, wanted))
