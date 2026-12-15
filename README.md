# crack128-factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Pras454/crack128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Pras454/crack128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

**Crack 128 Factorer** — factors batches of up to 128 integers below 2^62
into primes, in pure Python, as fast as possible.

How it stays fast:

- One `gcd` against the primorial of the primes below 1000 strips every
  small factor in C, instead of 168 Python-level trial divisions.
- Deterministic Miller-Rabin with size-tiered base sets: four bases below
  3.2e9, the proven seven-base set below 2^64.
- Pollard rho with Brent cycle search, differences accumulated into one
  product and a single gcd every 32 steps.
- Perfect squares split by integer square root; duplicate inputs are
  answered from a cache.

Reads the single file in `/input`, writes prime factors (non-decreasing,
space-separated, one line per number) to `/output`.

MIT licensed.
