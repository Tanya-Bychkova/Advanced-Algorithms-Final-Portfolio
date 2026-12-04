"""Question 1. Two recursive ways to calculate a value and count lucky rolls"""

from random import randint


# Part (a): The input n is a positive integer. The result is the pair (y, luck)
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

    return y, luck



def fun_one_step(n):
    


if __name__ == "__main__":
    # Part (b): These are independent runs, so their luck scores can differ
    print("Part (a), n = 4:", fun(4))
    print("Part (c), n = 4:", fun_one_step(4))
