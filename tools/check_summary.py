"""Check arithmetic only. No trajectories or network access required."""
import csv
from pathlib import Path
with (Path(__file__).resolve().parents[1]/"data"/"summary.csv").open(encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
m = {r["metric"]: int(r["count"]) for r in rows}
def require(ok, label):
    if not ok:
        raise SystemExit("Mismatch: " + label)
require(len(m) == len(rows) and all(v >= 0 for v in m.values()), "input")
require(m["runs"] == m["successes"] + m["timeouts"] == m["groups"] * m["per_group"] == 5000, "runs")
require(m["groups"] == m["all_success"] + m["mixed"] + m["all_timeout"] == 500, "groups")
require(m["near_stall"] <= m["off_center"] <= m["timeouts"], "subset")
n = sum(m[k] for k in ("t04_timeout","t05_timeout","t09_timeout"))
k = sum(m[t] for t in ("off_center","drawer","bowls"))
require(n <= m["timeouts"] and k <= m["timeouts"], "counts")
for name, num, den in [("episode success",m["successes"],m["runs"]),("mixed groups",m["mixed"],m["groups"]),("T04+T05+T09",n,m["timeouts"]),("three modes",k,m["timeouts"])]:
    print(f"{name}: {num}/{den} = {num/den:.2%}")
