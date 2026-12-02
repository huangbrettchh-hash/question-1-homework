"""在 Notebook 末尾补入对应 CODEBUDDY.md 第8节的“任务完成说明”单元格。"""
import json
from pathlib import Path

NB = Path("第一题-企业经营分析.ipynb")
CELL_ID = "completion-notes"
TEXT = """## 任务完成说明（对应 CODEBUDDY.md 第 8 节）

按“读取了哪份输入、结果保存在哪里、检查依据是什么、哪些问题仍未解决”逐小题交代。

| 小题 | 读取的输入 | 结果保存在哪里 | 检查依据 | 仍未解决/待核实 |
| --- | --- | --- | --- | --- |
| 1 | 课件 PDF、五栏模板、04-3 参考答案包 | `CODEBUDDY.md`、`notes/`、`references/`、`.gitignore` | `outputs/input-summary.md`（5 字段、998 行、原文件未变） | 推送 GitHub 需仓库地址与本人身份 |
| 2 | `data/` 四份原始表 | Notebook 输出 + `notes/task-brief.md` | 各表读入诊断、占位符/单位/取值/恒等式/键检查输出 | 单位不明 4 行、资产负值、员工异常、恒等式异常需回查来源 |
| 3 | 第 2 小题清洗后的 `fin1`/`fin2`、`reg_clean`、`prof_clean` | `outputs/firm_year_panel.csv` | 拼接 6680→5025、键唯一、两次连接行数与收入合计均不变、未匹配 11/58、读回 5025×16 且收入合计一致 | 未匹配登记 11 行、未匹配属性 58 行保留缺失 |
| 4 | `outputs/firm_year_panel.csv`（内存 `panel`） | `outputs/firm_year_metrics.csv` | 四项指标有效数 4707/4960/4799/3572；同比年份差校验；读回 5025×20 且利润率均值一致 | 缺期或基础字段缺失时指标为缺失 |
| 5 | `outputs/firm_year_metrics.csv`、两批原始财报文件 | `outputs/distribution.png`、Notebook 统计表 | 六年覆盖/缺失表、样本标准差 n−1、抽查 REP-E000081-2023-1 与 REP-E000002-2022-1 原值回查 | 缺失记录真实值无法估计，结论限于有效样本 |
| 6 | 含行业与指标的 `metrics` | `outputs/sample_comparison.png`、Notebook 对比表 | 24 组行业利润率表、5 对相邻年份全/平衡样本表、2020 制造业差异最大 | 统计差异不能证明因果 |
| 7 | 上述全部结果 + `outputs/report_data.json` | `outputs/企业经营分析报告.html`、本 Notebook | 重启内核顺序运行 12 个单元格全 ok；HTML 7 项数值核对一致；4 节 2 表 | 待推送 GitHub 并填写仓库/commit 链接 |

所有原始数据保持只读，结果均另存到 `outputs/`；处理决定与证据见 `notes/check-log.md`，可复用经验见 `notes/lessons.md`。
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
