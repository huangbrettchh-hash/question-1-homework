"""核对 HTML 报告中的关键数值与真实结果一致。"""
import json
from pathlib import Path

html = Path("outputs/企业经营分析报告.html").read_text(encoding="utf-8")
d = json.loads(Path("outputs/report_data.json").read_text(encoding="utf-8"))
checks = [
    ("收入均值", f"{d['分布']['营业收入']['均值']:,.2f}"),
    ("收入中位数", f"{d['分布']['营业收入']['中位数']:,.2f}"),
    ("利润率均值", f"{d['分布']['利润率']['均值']*100:.2f}%"),
    ("算术平均利润率", f"{d['行业算法']['算术平均利润率']*100:.2f}%"),
    ("汇总比率利润率", f"{d['行业算法']['汇总比率利润率']*100:.2f}%"),
    ("全样本差额", f"{d['样本范围']['全样本_均值差额']:,.2f}"),
    ("平衡样本差额", f"{d['样本范围']['平衡样本_均值差额']:,.2f}"),
]
for name, value in checks:
    print(f"{name:12s} {value:>12s}  {'OK' if value in html else 'MISSING'}")
