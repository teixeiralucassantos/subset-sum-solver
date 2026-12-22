# subset-sum-solver

The subset sum problem built entirely from scratch: does some
subset of a list of non-negative numbers add up to exactly a given
target, and if so, which one? Solved via dynamic programming in
O(n * target) time, useful for reconciliation-style questions like
"could these invoice line items add up to this reported total?"

## Decisions worth knowing

- **The DP table tries both including and excluding each number
  for every possible sum**, rather than attempting to enumerate
  subsets directly - `table[i][s]` is reachable if it was already
  reachable without the i-th number, or if `s - numbers[i-1]` was
  reachable before adding it. This considers every real subset's
  possible contribution without ever constructing the exponentially
  many subsets themselves.
- **`find_subset_sum` reconstructs one valid subset by walking the
  table backward**: at each step, if the target sum was already
  reachable *without* the current number, it's excluded (an
  arbitrary but consistent tie-break when both choices would work);
  otherwise it must have been required, so it's included and the
  remaining target shrinks accordingly.
- **Both numbers and the target are required to be non-negative.**
  Classic subset sum is defined over non-negative numbers; allowing
  negative values would require a different (offset-based) table
  indexing scheme entirely, so this is validated explicitly at
  input rather than producing a subtly wrong answer on inputs the
  implementation was never designed to handle.

## Usage

```python
from subset_sum_solver import has_subset_sum, find_subset_sum

has_subset_sum([3, 34, 4, 12, 5, 2], 9)   # True
find_subset_sum([3, 34, 4, 12, 5, 2], 9)  # e.g. [5, 4]
```

## Tests

`pytest` (13 tests) plus an end-to-end demo: checking whether
invoice line items can reconcile to a reported total, confirming an
unreachable target is correctly reported as impossible, verifying a
found subset respects repeated values in the input correctly, and
200 random number lists and targets all matching an exhaustive
brute-force search over every possible subset.

- `test_has_subset_sum_matches_a_brute_force_search_over_all_subsets`
  and the demo's larger-scale version are the strongest available
  correctness checks - exhaustive agreement with brute force is the
  only way to be fully confident the DP's include/exclude
  transition genuinely covers every real subset.

## Known limitations

- Only non-negative numbers and targets are supported; a variant
  allowing negative numbers would need a fundamentally different
  table-indexing approach and is out of scope here.
- The DP table is O(n * target) in both time and space, so this
  implementation is efficient for moderate targets but would use a
  large amount of memory for a very large target value, even with a
  small number of input numbers.
