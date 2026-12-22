"""The subset sum problem built from scratch: does some subset of a
list of non-negative numbers add up to exactly a given target, and
if so, which one? Solved via dynamic programming in O(n * target)
time - a table of which sums are reachable using only the first i
numbers, which also lets the actual subset be reconstructed
afterward by walking the table backward."""

from __future__ import annotations

__all__ = ["SubsetSumError", "has_subset_sum", "find_subset_sum"]


class SubsetSumError(ValueError):
    pass


def _validate(numbers: list[int], target: int) -> None:
    if target < 0:
        raise SubsetSumError("target must be non-negative")
    if any(n < 0 for n in numbers):
        raise SubsetSumError("all numbers must be non-negative")


def _build_table(numbers: list[int], target: int) -> list[list[bool]]:
    """`table[i][s]` is True exactly when some subset of
    `numbers[:i]` sums to exactly `s`. Built bottom-up: each number
    either gets included (if `s - numbers[i-1]` was already
    reachable using the numbers before it) or excluded (if `s` was
    already reachable without it) - trying both possibilities for
    every number is what guarantees every actual subset is
    eventually considered, without ever enumerating the
    exponentially many subsets directly."""
    n = len(numbers)
    table = [[False] * (target + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        table[i][0] = True  # the empty subset always sums to 0

    for i in range(1, n + 1):
        number = numbers[i - 1]
        for s in range(target + 1):
            table[i][s] = table[i - 1][s] or (s >= number and table[i - 1][s - number])

    return table


def has_subset_sum(numbers: list[int], target: int) -> bool:
    _validate(numbers, target)
    return _build_table(numbers, target)[len(numbers)][target]


def find_subset_sum(numbers: list[int], target: int) -> list[int] | None:
    """Returns one subset of `numbers` summing to exactly `target`,
    or `None` if no such subset exists. The subset is reconstructed
    by walking the DP table backward from `table[n][target]`: at
    each step, if excluding the current number still left the same
    sum reachable using only the earlier numbers, it wasn't needed;
    otherwise it must have been included, so it's added to the
    result and the search continues for the remainder."""
    _validate(numbers, target)
    table = _build_table(numbers, target)
    n = len(numbers)

    if not table[n][target]:
        return None

    chosen = []
    remaining = target
    for i in range(n, 0, -1):
        number = numbers[i - 1]
        # If the target sum was already reachable without this
        # number (using only the numbers before it), excluding it
        # is preferred - an arbitrary but consistent tie-break for
        # the (common) case where both including and excluding it
        # would still reach the target. Only when exclusion would
        # make the target unreachable is the number genuinely
        # required.
        if not table[i - 1][remaining]:
            chosen.append(number)
            remaining -= number

    return chosen
