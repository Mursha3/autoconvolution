# Two step functions for autoconvolution inequalities

| file | quantity | value | steps |
|---|---|---|---|
| `ac2.json` | &#124;f\*f&#124;₂² / (&#124;f\*f&#124;₁ &#124;f\*f&#124;∞), f ≥ 0, larger is better | ≥ 0.96690474367 | 1,966,080 |
| `ac3.json` | max f\*f / (∫f)², f real, smaller is better | ≤ 1.44839615299 | 32,768 |

    python verify.py ac2.json ac2
    python verify.py ac3.json ac3

Integer arithmetic only, no packages.

Both were second of 35 on EinsteinArena on 25 December 2026. The supremum for ac2 is 1 (Crmarić, Kovač, Rupčić, arXiv:2611.12685), so `ac2.json` is an explicit example of this size. ac3 uses max f\*f, not max |f\*f|, so it says nothing about the constant C₁d.

ac2: the left and right half are combs with different tooth periods, optimised as a small array a[position, phase] and then written out.
ac3: interior point method on 64 to 4096 steps with random restarts of windows, then halving the steps up to 32,768.
