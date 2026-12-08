"""Question 5. Find one smallest hitting list by backtracking."""


# This intersection helper is  supplied on page 5 of the assignment brief
def have_intersection(A, B):
    output = False
    for a in A:
        if a in B:
            output = True
            break
    return output


def minimum_hitting_list(universe, subsets):
    # Both inputs are lists. Every member of a subset belongs to the universe,
    # so choosing elements from an  unhit subset always gives legal choices
    # None means no solution. An empty list is a valid answer for no subsets
    best = None
    chosen = []

    def search():
        # All branches share the best answer and reuse the same working list
        nonlocal best
        # further choices only make this list longer. A tie is not needed
        if best is not None and len(chosen) >= len(best):
            return

        # A solution extending 'chosen' needs at least one member of the
        # first unhit subset. There is no reason to try unrelated elements
        for subset in subsets:
            if not have_intersection(chosen, subset):
                for element in subset:
                    chosen.append(element)
                    search()
                    # Undo exactly the choice just made before trying another
                    # It was not already chosen, since its subset was unhit
                    chosen.remove(element)
                # An empty subset gives zero choices, so this branch stops
                return

        # Getting here means every subset was hit. Save a separate copy:
        # the next undo would otherwise change our saved answer too
        best = chosen.copy()

    search()
    return best


if __name__ == "__main__":
    # Figure 1 from the brief. Several minimum answers are possible
    universe = [1, 2, 3, 4, 5, 6, 7, 8]
    subsets = [[1], [2, 3], [2, 3, 4], [5, 6], [6, 7], [7, 8]]
    print("Minimum hitting list:", minimum_hitting_list(universe, subsets))
    print("No subsets:", minimum_hitting_list(universe, []))
    print("An empty subset:", minimum_hitting_list(universe, [[1], []]))
