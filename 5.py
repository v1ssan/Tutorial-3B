"""
In Roman numerals, a smaller number before a larger one means subtraction.
For example:
IV → 4  (5 - 1)
XL → 40 (50 - 10)

Write a function apply_subtraction_rule(values)
that takes a list of integers (like [10, 1, 5])
and returns the correct total following the Roman rules.

Example:
apply_subtraction_rule([10, 1, 5])
14  # because 10 + (5 - 1)

apply_subtraction_rule([1, 5])
4

Hint:
Loop through values. If a smaller number precedes a larger one, subtract it.
Otherwise, add it.
"""