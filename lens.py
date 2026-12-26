import sys
d = float(sys.argv[1]) if len(sys.argv) > 1 else -2.5
f = 1.0 / d if d != 0 else float("inf")
print(f"Power {d:+.2f} D -> focal length {f:.3f} m ({f*100:.1f} cm)")
