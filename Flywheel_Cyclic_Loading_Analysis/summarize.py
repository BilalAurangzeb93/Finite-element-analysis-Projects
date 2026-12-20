"""Compare global maxima at matched speeds using Python 3."""
import csv
from pathlib import Path

with (Path(__file__).parent / "data/step_ends.csv").open(newline="") as source:
    rows = list(csv.DictReader(source))
if [int(r["rpm"]) for r in rows] != [10000, 12000, 0] * 2:
    raise ValueError("Expected two cycles of 10000, 12000 and 0 rpm")


def reduction(key, first, last):
    return 100 * (1 - float(rows[last-1][key]) / float(rows[first-1][key]))


stress = "max_von_mises_MPa"
disp = "max_total_deformation_mm"
print(f"Stress reduction at 10,000 rpm between cycles = {reduction(stress, 1, 4):.2f}%")
print(f"Deformation reduction on first unloading = {reduction(disp, 2, 3):.2f}%")
for step in (3, 6):
    print(f"Residual von Mises stress at step {step} = {float(rows[step-1][stress]):.3f} MPa")
