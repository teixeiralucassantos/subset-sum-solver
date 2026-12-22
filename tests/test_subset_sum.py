import itertools
import random

import pytest

from subset_sum_solver import SubsetSumError, find_subset_sum, has_subset_sum


class TestValidation:
    def test_a_negative_target_raises(self):
        with pytest.raises(SubsetSumError):
            has_subset_sum([1, 2], -1)

    def test_a_negative_number_in_the_list_raises(self):
        with pytest.raises(SubsetSumError):
            has_subset_sum([-1, 2], 3)


class TestHasSubsetSum:
    def test_a_known_true_example(self):
        assert has_subset_sum([3, 34, 4, 12, 5, 2], 9)

    def test_a_known_false_example(self):
        assert not has_subset_sum([1, 2, 3], 100)

    def test_the_empty_subset_always_sums_to_zero(self):
        assert has_subset_sum([], 0)
        assert has_subset_sum([5, 10], 0)

    def test_a_single_number_matching_the_target_exactly(self):
        assert has_subset_sum([5], 5)

    def test_an_empty_list_cannot_reach_a_positive_target(self):
        assert not has_subset_sum([], 5)


class TestFindSubsetSum:
    def test_returns_none_when_no_subset_reaches_the_target(self):
        assert find_subset_sum([1, 2, 3], 100) is None

    def test_a_found_subset_actually_sums_to_the_target(self):
        numbers = [3, 34, 4, 12, 5, 2]
        found = find_subset_sum(numbers, 9)
        assert found is not None
        assert sum(found) == 9

    def test_a_found_subset_is_a_genuine_sub_multiset_of_the_input(self):
        """The returned subset must actually be composed of real
        elements from the input (respecting how many times each
        value appears), not just any list of numbers that happens
        to sum to the target."""
        numbers = [2, 2, 3, 5]
        found = find_subset_sum(numbers, 7)
        assert found is not None
        remaining = list(numbers)
        for value in found:
            assert value in remaining
            remaining.remove(value)

    def test_the_empty_target_returns_an_empty_subset(self):
        assert find_subset_sum([1, 2, 3], 0) == []


class TestRandomStressAgainstBruteForce:
    def test_has_subset_sum_matches_a_brute_force_search_over_all_subsets(self):
        """The core correctness property: across many random
        number lists and targets, has_subset_sum's answer must
        match an exhaustive brute-force check over every possible
        subset - the only way to be fully confident the DP
        transition (include vs. exclude each number) considers
        every real subset without actually enumerating them all."""
        rng = random.Random(1)
        for _ in range(100):
            n = rng.randint(0, 12)
            numbers = [rng.randint(0, 15) for _ in range(n)]
            target = rng.randint(0, sum(numbers) if numbers else 5)

            expected = any(
                sum(combo) == target
                for r in range(len(numbers) + 1)
                for combo in itertools.combinations(numbers, r)
            )
            assert has_subset_sum(numbers, target) == expected

    def test_find_subset_sum_returns_a_valid_subset_whenever_one_exists(self):
        rng = random.Random(2)
        for _ in range(100):
            n = rng.randint(0, 12)
            numbers = [rng.randint(0, 15) for _ in range(n)]
            target = rng.randint(0, sum(numbers) if numbers else 5)

            found = find_subset_sum(numbers, target)
            if has_subset_sum(numbers, target):
                assert found is not None
                assert sum(found) == target
                remaining = list(numbers)
                for value in found:
                    assert value in remaining
                    remaining.remove(value)
            else:
                assert found is None
