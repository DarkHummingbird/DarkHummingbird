"""Compare paired, adjudicated model outcomes by scene."""
import csv
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation

groups = defaultdict(list)
seen = set()
with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
    for i, row in enumerate(csv.DictReader(f), 2):
        try:
            key, scene = row["id"].strip(), row["scene"].strip()
            scores = [row[k] for k in ("a_ok", "b_ok")]
            costs = [Decimal(row[k]) for k in ("a_cost", "b_cost")]
            if not key or key in seen or not scene or None in row:
                raise ValueError
            if any(s not in ("0", "1") for s in scores):
                raise ValueError
            if any(not c.is_finite() or c < 0 for c in costs):
                raise ValueError
        except (AttributeError, KeyError, TypeError, ValueError, InvalidOperation):
            sys.exit(f"第 {i} 行编号重复或字段异常，请对照 example.csv")
        seen.add(key)
        groups[scene].append((int(scores[0]), int(scores[1]), *costs))
if not seen:
    sys.exit("缺少配对数据")
for scene, rows in groups.items():
    print(f"{scene}  n={len(rows)}")
    for j, label in enumerate("AB"):
        passed = sum(r[j] for r in rows)
        unique = sum(r[j] > r[1-j] for r in rows)
        cost = sum(r[j+2] for r in rows)
        unit = f"{cost / passed:.2f}" if passed else "不可估"
        print(f"{label}  可用率 {passed/len(rows):.1%}  仅本方通过 {unique}  单位可用成本 {unit}")
