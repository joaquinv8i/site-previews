"""Usage: python3 contrast.py <hex1> <hex2>  -> prints WCAG contrast ratio (needs >= 4.5)."""
import sys

def lum(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

a, b = sorted([lum(sys.argv[1]), lum(sys.argv[2])], reverse=True)
r = round((a + .05) / (b + .05), 2)
print(r, "PASS" if r >= 4.5 else "FAIL")
