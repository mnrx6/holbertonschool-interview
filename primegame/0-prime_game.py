#!/usr/bin/python3
"""Prime Game."""


def isWinner(x, nums):
    """Return the player who wins the most rounds."""
    if x <= 0 or not nums:
        return None

    max_num = max(nums)
    primes = [True] * (max_num + 1)
    primes[0] = False

    if max_num >= 1:
        primes[1] = False

    for i in range(2, int(max_num ** 0.5) + 1):
        if primes[i]:
            for j in range(i * i, max_num + 1, i):
                primes[j] = False

    prime_count = [0] * (max_num + 1)

    for i in range(1, max_num + 1):
        prime_count[i] = prime_count[i - 1] + primes[i]

    maria = 0
    ben = 0

    for n in nums[:x]:
        if prime_count[n] % 2 == 0:
            ben += 1
        else:
            maria += 1

    if maria > ben:
        return "Maria"

    if ben > maria:
        return "Ben"

    return None
