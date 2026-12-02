"""在第1小题题目后插入作答区文字（若不存在则新建）。"""
import json
from pathlib import Path

NB = Path("第一题-企业经营分析.ipynb")
CELL_ID = "q1-project-response"
TEXT = """**第 1 小题作答**

**目录结构。** 项目根目录即 Notebook 所在目录，按用途组织：

```text
第一题/
├── CODEBUDDY.md              项目规则
├── README.md                 项目说明与复跑方法
├── requirements.txt          依赖及版本
├── 第一题-企业经营分析.ipynb  作答 Notebook（按 7 小题顺序）
├── data/                     四份原始数据，只读，不上传 GitHub
├── outputs/                  分析表、图表、HTML 报告及检查摘要
├── scripts/                  实际使用的脚本（含各单元格源码）
├── references/               数据字典与处理依据
├── notes/                    任务说明书、计划、AI 交互、检查记录、迭代经验
└── logs/                     命令输出与完整报错
```

原始数据、Notebook 与结果分开存放；`data/` 不进入 Git，保证原始只读、结果可重建。

**主要规则。** 写在 `CODEBUDDY.md`，覆盖四方面：①路径——所有相对路径以项目根目录为起点，从 `data/` 只读输入、结果另存 `outputs/`；②数据处理——按 04-3 七步流程，四步清洗（读入诊断→整理文本→转换类型→检查重复与键），占位符统一缺失不填补，金额统一万元，同键冲突查来源不任取一行，连接后核对行数与未匹配，同比用相邻上一年度；③结果检查——列出空键、完整重复、同键冲突明细，核对连接前后行数/合计/有效数，保存后读回检查，区分“可复现”与“正确”；④迭代经验——过程记录放 `notes/`（`task-brief.md`、`plan.md`、`ai-interactions.md`、`check-log.md`、`lessons.md`），日志放 `logs/`。

**存放位置。** 规则文件 `CODEBUDDY.md`；过程记录与迭代经验在 `notes/`，命令输出在 `logs/`；数据字典在 `references/data-dictionary.md`；实际脚本在 `scripts/`；检查依据在 `notes/check-log.md`。

**验证 CodeBuddy 理解。** 先让它读 `CODEBUDDY.md` 并复述目录结构、关键规则（原文件只读、另存结果、七步流程、四步清洗、万元单位、同键冲突处理、相邻年度同比、经验写入 `notes/lessons.md`），逐项核对无误；再交一个小任务——读取 `data/enterprise_registry.csv` 统计字段与行数，并把摘要保存到 `outputs/input-summary.md`。打开实际摘要核对到 5 个字段、998 行，保存位置正确，原始文件前 16 字节未变，据此确认规则被理解并落实，而非仅凭口头声明。
"""

nb = json.loads(NB.read_text(encoding="utf-8"))
idx = next(i for i, c in enumerate(nb["cells"]) if c.get("id") == "q1-project")
target = next((c for c in nb["cells"] if c.get("id") == CELL_ID), None)
if target is None:
    nb["cells"].insert(idx + 1, {
        "cell_type": "markdown", "id": CELL_ID, "metadata": {},
        "source": TEXT.splitlines(keepends=True),
    })
    print("inserted", CELL_ID)
else:
    target["source"] = TEXT.splitlines(keepends=True)
    print("updated", CELL_ID)
NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved", NB)
