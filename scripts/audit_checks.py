"""逐项核对 CODEBUDDY.md 第5节结果检查方法在 Notebook 中的落实。"""
import json
from pathlib import Path

nb = json.loads(Path("第一题-企业经营分析.ipynb").read_text(encoding="utf-8"))
code_text = "\n".join(
    "".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"
)
checks = {
    "键检查-空键/重复/冲突": ["is_duplicated", "完整重复", "同键"],
    "键检查-firm_id唯一": ["firm_id"],
    "行数核对": ["连接前行数", "连接后行数"],
    "收入合计核对": ["收入合计", "revenue"].__class__ and ["收入合计"],
    "有效数": ["有效记录数", "drop_nulls", "is_not_null"],
    "读回检查-行列": ["读回检查", "back.height"],
    "读回检查-关键数值": ["关键数值", "assert", "== 5025"],
    "图表检查": ["set_title", "set_ylabel", "直方图", "箱形图"],
    "三类判断": ["停止", "ValueError", "保留"],
    "可复现不等于正确": ["抽查", "回算"],
}
for name, keys in checks.items():
    hits = [k for k in keys if k in code_text]
    print(f"{name:24s} {'OK' if hits else 'MISSING'}  hits={hits}")
