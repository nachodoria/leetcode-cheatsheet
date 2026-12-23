# Try every option, undo, try the next. This is a template (pseudocode)
def backtrack(curr, OTHER_ARGUMENTS...):
    if (BASE_CASE):  # a full solution (or dead end) was reached
        # TODO: modify answer
        return

    ans = 0  # number of solutions found

    for (ITERATE_OVER_INPUT):  # every choice available at this step
        # TODO: modify current state
        ans += backtrack(curr, OTHER_ARGUMENTS...)  # recurse with that choice
        # TODO: undo modification of current state

    return ans  # total
