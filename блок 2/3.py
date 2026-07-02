def prime_factors(n):
    factors = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 2
    if n > 1:
        factors.append(n)
    return factors

n = 56
print(prime_factors(n))

# оценка времени: сложность O(sqrt(n))
# оценка памяти: сложность O(1)