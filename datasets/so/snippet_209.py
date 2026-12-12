from l3.Runtime import _l_
[x for x in X if P(x)]
_l_(2544)

[f(x) for x in X if P(f(x))]
_l_(2545)

primes_cubed = [x*x*x for x in range(1000) if prime(x)]
_l_(2546)

prime_cubes = [x*x*x for x in range(1000) if prime(x*x*x)]
_l_(2547)

prime_cubes = filter(prime, [x*x*x for x in range(1000)])
_l_(2548)

