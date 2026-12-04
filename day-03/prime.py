"""Day 3: prime check.

Check whether an integer is prime and list all primes up to a limit.
"""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(1) is False
    assert is_prime(4) is False
    assert is_prime(15) is False
    assert is_prime(97) is True
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    print("All prime checks passed.")
    print(primes_up_to(30))
