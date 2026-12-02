"""在 Notebook 的完成说明后补入单位换算核对证据。"""
import json
from pathlib import Path

NB = Path("第一题-企业经营分析.ipynb")
CELL_ID = "unit-audit-note"
TEXT = """## 单位换算核对（对应 CODEBUDDY.md 第 1、5 节）

原始两批财报仅含三种金额单位，无单独“万”。核对脚本 `scripts/audit_units.py` 对清洗结果逐单位核查：

| 原始单位 | 原始行数 | 换算规则 | 清洗后有效收入范围（万元） |
| --- | --- | --- | --- |
| 元 | 1833 | ÷ 10000 | 0.00 ~ 519,351.00 |
| 万元 | 4839 | 保持不变 | 0.00 ~ 595,413.00 |
| 百万元 | 4 | × 100 | 9,687.31 ~ 15,184.82 |
| 单位为空 | 4（每批 2 行） | 五项金额全记缺失 | — |

抽查：元 `109889900 → 10,988.99` 万元；万元 `1464.92 → 1,464.92` 万元；百万元 `96.8731 → 9,687.31` 万元。单位不明的 4 行，五项金额非空数均为 0，确认已全部记缺失。金额统一为万元，与规则一致。
"""

nb = json.loads(NB.read_text(encoding="utf-8"))
target = next((c for c in nb["cells"] if c.get("id") == CELL_ID), None)
if target is None:
    nb["cells"].append({
        "cell_type": "markdown", "id": CELL_ID, "metadata": {},
        "source": TEXT.splitlines(keepends=True),
    })
    print("inserted", CELL_ID)
else:
    target["source"] = TEXT.splitlines(keepends=True)
    print("updated", CELL_ID)
NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved", NB)
