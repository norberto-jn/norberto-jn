import re
import sys

path = sys.argv[1]
svg = open(path, encoding="utf-8").read()
cells = list(re.finditer(r'<rect class="c[^"]*" x="([\d.]+)" y="([\d.]+)"[^>]*/>', svg))
last_x = max(float(m.group(1)) for m in cells)
filled = {float(m.group(2)) for m in cells if float(m.group(1)) == last_x}
rows = sorted({float(m.group(2)) for m in cells})
missing = [y for y in rows if y not in filled]
x = f"{last_x:g}"
extra = "".join(f'<rect class="c" x="{x}" y="{y:g}" rx="2" ry="2"/>' for y in missing)
end = cells[-1].end()
open(path, "w", encoding="utf-8").write(svg[:end] + extra + svg[end:])
print(f"added {len(missing)} cells at x={x}")
