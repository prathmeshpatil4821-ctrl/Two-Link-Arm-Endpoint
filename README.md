# Two-Link Arm Endpoint

A synthetic 2D geometry exercise only, with no robot connection or physical control. Supply two positive link lengths in cm (up to 1,000,000), then the first angle from the positive x-axis and the second angle relative to the first link, in degrees.

**How it works:** Add the x and y components of two vectors, using the sum of the angles for the second vector.

```sh
python endpoint.py 10 5 0 90
```
Expected:
```text
Endpoint: (10.000, 5.000) cm
```
No extra packages.
