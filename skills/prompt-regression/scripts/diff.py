"""List changed and unchanged checks without netting regressions against fixes."""
import csv
import sys

groups = {"01": "修复", "10": "退化", "00": "仍失败", "11": "稳定通过"}
items = {k: [] for k in groups}
seen = set()
with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
    for i, row in enumerate(csv.DictReader(f), 2):
        try:
            pair = row["id"].strip(), row["check"].strip()
            states = row["before"], row["after"]
            if not all(pair) or pair in seen or None in row:
                raise ValueError
            if any(s not in ("0", "1") for s in states):
                raise ValueError
        except (AttributeError, KeyError, ValueError):
            sys.exit(f"第 {i} 行检查项重复或字段异常，请对照 example.csv")
        seen.add(pair)
        items["".join(states)].append(" / ".join(pair))
if not seen:
    sys.exit("缺少检查数据")
for k, title in groups.items():
    print(title, len(items[k]), "、".join(items[k]))
