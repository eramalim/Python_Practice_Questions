--Problem StatementGiven a non-empty list of integers nums, return the sum of all elements in


def sum_all_elements(nums: list[int]) -> int:
    total = 0

    for i in nums:
        total += i

    return total
