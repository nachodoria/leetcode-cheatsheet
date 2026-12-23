# Recursion + memo: each state is solved once
from functools import cache  # FIXED: import was missing


def fn(arr):
    @cache  # remembers results by STATE
    def dp(STATE):
        if BASE_CASE:  # smallest problem, answer is known
            return 0
        return RECURRENCE_RELATION(STATE)  # build from smaller states

    return dp(STATE_FOR_WHOLE_INPUT)  # solve the full problem
