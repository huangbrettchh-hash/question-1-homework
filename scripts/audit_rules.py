"""核对 CODEBUDDY.md 关键口径在 Notebook 作答中的落实情况。"""
import json
from pathlib import Path

nb = json.loads(Path("第一题-企业经营分析.ipynb").read_text(encoding="utf-8"))
checks = {
    "q1-project-response": ["目录结构", "CODEBUDDY.md", "notes/", "验证"],
    "q1-clean-response": ["读取", "单位", "仍需进一步核实"],
    "q1-compare-response": ["算术平均利润率", "汇总比率", "全样本", "平衡样本", "不能证明因果"],
    "q1-report-response": ["经营表现", "指标算法", "样本范围", "数据局限"],
}
for cid, keys in checks.items():
    cell = next((c for c in nb["cells"] if c.get("id") == cid), None)
    text = "".join(cell["source"]) if cell else ""
    print(f"\n[{cid}] exists={bool(cell)} chars={len(text)}")
    for k in keys:
        print(f"   {k:12s} {'OK' if k in text else 'MISSING'}")
