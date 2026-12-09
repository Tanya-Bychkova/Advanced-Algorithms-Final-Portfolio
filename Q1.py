"""Question 1. Two recursive ways to calculate a value and count lucky rolls"""

from random import randint


# Part (a): The input n is a positive integer. The result is the list [y, luck]
def fun(n):
    # Every call rolls once, including the calls for n = 1 and n = 2.
    luck = 0
    dice = randint(1, 6)
    if dice == 6:
        luck = 1

    if n == 1:
        y = 1
    elif n == 2:
        y = 2
    else:
        # the brief makes two separate calls at n - 1. Keep both of them:
        # the first one's y is used here, but its luck score is discarded
        y = fun(n - 1)[0] + 2 * fun(n - 2)[0]
        # only this new call passes its luck score back up to the current call
        luck = fun(n - 1)[1] + luck

    return [y, luck]


# Part (c). This helper keeps one extra value so it only neds ONE earlier call
def values_one_step(n):
    # One roll belongs to this level of the recursion
    current_luck = 0
    if randint(1, 6) == 6:
        current_luck = 1

    # The three entries mean [current y, previous y, accumulated luck]
    # For n=1 the middle entry is unused. At n=2 the previous y is 1
    # Both base cases must stop here: luck at n= 2 counts only its own roll
    if n == 1:
        return [1, 0,  current_luck]
    if n == 2:
        return [2, 1, current_luck]

    previous = values_one_step(n - 1)
    # From this level, previous[0] is y(n-1), and previous[1] is y(n-2)
    y = previous[0] + 2*previous[1]
    return [y, previous[0], current_luck + previous[2]]


def fun_one_step(n):
    # The extra middle value is only for the calculation. Return the same
    # two entries as part (a) so the caller can use either function.
    values = values_one_step(n)
    return [values[0], values[2]]


if __name__ == "__main__":
    # Part (b): These are independent runs, so their luck scores can differ
    print("Part (a), n = 4:", fun(4))
    print("Part (c), n = 4:", fun_one_step(4))
