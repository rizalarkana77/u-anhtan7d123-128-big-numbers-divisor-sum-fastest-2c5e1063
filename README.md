# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rizalarkana77/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rizalarkana77/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the [make.fun](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
bounty "128 Big Numbers Divisor Sum: Fastest Python".

`main.py` (Python 3, standard library only) reads the only
`/input/<id>.in` file — N followed by N integers below 2^62 — and
writes sigma(X), the sum of all positive divisors of each X, one per
line to `/output/<id>.out`.

Factorisation is built for the 0.75 s cap: trial division by every
prime below 1000 strips small factors first, deterministic Miller-Rabin
(bases valid below 2^64) settles primes instantly, and Pollard's rho
with Brent's cycle search and batched gcd splits the hard semiprime
remainders. Distinct inputs are cached, so repeats cost nothing.

Verified locally: the corrected official examples (28, 999999938,
1000000018000000080), brute-force agreement for every X below 500, and
a synthetic worst case (5 semiprimes with 31-bit factors, 11 with
27-bit factors, 112 random 62-bit numbers) in about 0.2 s.

## License

MIT — see [LICENSE](LICENSE).
