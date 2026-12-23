# Fill a table from the smallest state up (no recursion)
def fn(arr):
    if BASE_CASE:  # trivial input
        return 0

    dp = [BASE_CASE] * (STATE_FOR_WHOLE_INPUT + 1)  # one slot per state

    # smallest to biggest
    for STATE in range(SMALLEST_SUBPROBLEM, STATE_FOR_WHOLE_INPUT + 1):
        if BASE_CASE:
            dp[STATE] = BASE_CASE  # known answers
        else:
            dp[STATE] = RECURRENCE_RELATION(STATE)  # uses earlier entries of dp

    return dp[STATE_FOR_WHOLE_INPUT]  # answer for the whole input
