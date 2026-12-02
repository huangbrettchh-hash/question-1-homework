"""把 scripts/cells/ 中的清洗代码写入 Notebook 对应单元格。"""
import json
from pathlib import Path

NB = Path("第一题-企业经营分析.ipynb")
MAP = {
    "q1-registry-code": "scripts/cells/s2_registry.py",
    "q1-profile-code": "scripts/cells/s2_profile.py",
    "q1-financial-1-code": "scripts/cells/s2_finance1.py",
    "q1-financial-2-code": "scripts/cells/s2_finance2.py",
    "q1-concat-code": "scripts/cells/s3_concat.py",
    "q1-join-registry-code": "scripts/cells/s3_join_registry.py",
    "q1-join-profile-code": "scripts/cells/s3_join_profile.py",
    "q1-metrics-code": "scripts/cells/s4_metrics.py",
    "q1-coverage-code": "scripts/cells/s5_coverage.py",
    "q1-distribution-code": "scripts/cells/s5_distribution.py",
    "q1-source-check-code": "scripts/cells/s5_source_check.py",
    "q1-profit-comparison-code": "scripts/cells/s6_profit.py",
    "q1-sample-comparison-code": "scripts/cells/s6_sample.py",
    "q1-report-code": "scripts/cells/s7_report.py",
}

nb = json.loads(NB.read_text(encoding="utf-8"))
for cell in nb["cells"]:
    cid = cell.get("id")
    if cid in MAP:
        code = Path(MAP[cid]).read_text(encoding="utf-8")
        cell["source"] = code.splitlines(keepends=True)
        cell["execution_count"] = None
        cell["outputs"] = []
        print(f"updated {cid} ({len(code)} chars)")

NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved", NB)
