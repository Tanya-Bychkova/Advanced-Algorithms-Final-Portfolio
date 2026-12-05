"""Question 2. Find the value paired with a key using binary search."""


def fun(pairs, k):
    # Each entry is [integer key, value]. The keys are already in increasing
    # order, so the function can search the list exactly as it was supplied
    left = 0
    right = len(pairs) - 1

    # Both ends are included. when left equals right there is one key to check
    while left <= right:
        middle = (left + right) // 2
        middle_key = pairs[middle][0]

        if middle_key == k:
            # The question asks for the second entry -> "Si"
            return pairs[middle][1]
        if middle_key < k:
            # This key and everything to its left are too small
            left = middle + 1
        else:
            # This key and everything to its right are too large
            right = middle - 1

    # The remaining interval is empty. None represents an unsuccessful search
    return None


if __name__ == "__main__":
    elements = [[5, "B"],  [8, "O"], [14, "Si"], [16, "S"], [19, "K"],
                [29, "Cu"], [47, "Ag"], [72, "Hf"], [92, "U"]]
    # The second example  searches between two neighbouring keys
    for wanted in [14, 15]:
        print("Key", wanted, "->", fun(elements, wanted))
