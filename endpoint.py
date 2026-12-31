import math
import sys

def endpoint(l1, l2, a1, a2):
    t1 = math.radians(a1 % 360)
    t2 = t1 + math.radians(a2 % 360)
    return l1 * math.cos(t1) + l2 * math.cos(t2), l1 * math.sin(t1) + l2 * math.sin(t2)

def main():
    try:
        l1, l2, a1, a2 = map(float, sys.argv[1:])
        if not all(map(math.isfinite, (l1, l2, a1, a2))) or not (
            0 < l1 <= 1e6 and 0 < l2 <= 1e6
        ):
            raise ValueError
    except ValueError:
        print("Invalid input")
        return 1
    x, y = endpoint(l1, l2, a1, a2)
    # Avoid displaying negative zero after rounding.
    x = 0.0 if abs(x) < 0.0005 else x
    y = 0.0 if abs(y) < 0.0005 else y
    print(f"Endpoint: ({x:.3f}, {y:.3f}) cm")
    return 0

if __name__ == "__main__":
    sys.exit(main())
