# 第一题 企业经营分析

从本目录启动 [Notebook](第一题-企业经营分析.ipynb)，按七个小题依次完成作业。

`data/` 中包含两批财报、企业登记表和企业年度属性表，共四份合成教学数据。数据说明、清洗规则和列名解释均在 Notebook 中。CSV 为 UTF-8 逗号格式，Excel 使用 `data` 页，第一行为列名。

建议安装 `polars`、`openpyxl` 和 `matplotlib`。金额清洗后统一为万元。保存实际运行输出，并按第 7 小题要求制作独立 HTML 报告。四份课程数据留在本地，不上传 GitHub。

## 项目结构

```text
CODEBUDDY.md              项目规则（路径、处理、检查、经验保存）
README.md                 本说明
requirements.txt          依赖及版本
第一题-企业经营分析.ipynb  作答 Notebook
data/                     四份原始数据，只读，不上传
outputs/                  分析结果与检查报告
scripts/                  实际使用的脚本
references/               数据字典与处理依据
notes/                    任务说明书、计划、过程记录、AI 交互与迭代经验
logs/                     命令输出与完整报错
```

完整规则见 `CODEBUDDY.md`，处理口径见 `references/data-dictionary.md`。

## 复跑方法

1. 在项目根目录安装依赖：`pip install -r requirements.txt`
2. 从项目根目录启动 Jupyter，打开 `第一题-企业经营分析.ipynb`。
3. 重启内核后，从头到尾顺序运行全部单元格，保留实际输出。
4. 检查 `outputs/` 中的表格、图表与 HTML 报告是否与 Notebook 一致。

## 过程记录

- `notes/task-brief.md`：五栏任务说明书
- `notes/plan.md`：实施清单与停止条件
- `notes/ai-interactions.md`：AI 交互与人工核对
- `notes/check-log.md`：人工检查与修改记录
- `notes/lessons.md`：迭代经验与验证状态
