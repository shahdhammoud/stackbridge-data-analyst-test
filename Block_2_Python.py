# Block 2: Python

# Task 1: Isomorphisms
def is_isomorphic(s: str, t: str) -> bool:
    map_s = {}
    map_t = {}

    for c1, c2 in zip(s, t):
        if c1 in map_s and map_s[c1] != c2:
            return False
        if c2 in map_t and map_t[c2] != c1:
            return False
        map_s[c1] = c2
        map_t[c2] = c1

    return True

# Time complexity: O(n)
# Space complexity: O(1) - at most 26 characters in each dictionary


# Task 2: Natural Sequence
def missing_number(nums: list) -> int:
    n = len(nums) + 1
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(nums)

# Time complexity: O(n)
# Space complexity: O(1)


# Task 3: Factorization
def prime_factors(n: int) -> list:
    factors = []
    divisor = 2

    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1

    if n > 1:
        factors.append(n)

    return factors

# Time complexity: O(sqrt(n))
# Space complexity: O(log n)
