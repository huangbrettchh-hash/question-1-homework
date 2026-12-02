# 人工检查与修改记录

> 每次改动写清：数据发生了什么变化、为什么允许改、哪份证据支持。失败记录与修改过程保留，不覆盖。

## 检查 1　CodeBuddy 对规则文件的理解验证

- **目的**：确认 CodeBuddy 读取的是本项目的 `CODEBUDDY.md`，并准确理解目录结构与项目规则。
- **方法**：先复述目录结构与关键规则，再交小任务（读取输入、统计字段与行数、结果另存指定位置），核对实际文件与输入是否变化。
- **复述核对**：目录为根目录 Notebook + `data/`、`outputs/`、`scripts/`、`references/`、`notes/`、`logs/`；`data/` 只读且不上传；规则含七步流程、四步清洗、占位符统一缺失、单位统一万元、同键冲突不任取一行、连接核对、相邻年度同比、经验写入 `notes/lessons.md`。
- **小任务结果**：读取 `data/enterprise_registry.csv`，5 字段、998 行；摘要保存到 `outputs/input-summary.md`；原始文件仅只读，未覆盖。
- **依据**：`outputs/input-summary.md`（含字段、行数、原始文件前 16 字节 hex）。

## 检查 2　Git 初始化与首次提交

- **操作**：`git init` 后提交目录、规则、过程记录与 Notebook。
- **结果**：root commit `6ac6f17`，12 个文件；`.gitignore` 排除 `data/`、课件与临时文件。
- **待办**：推送 GitHub 需要仓库地址；首次提交用单次临时身份，推送前改为本人 GitHub 身份。

## 检查 3　数据清洗关键结果核对

- **登记表**：998 行，日期逻辑异常 0，完整重复 0，`firm_id` 非空唯一。
- **属性表**：5244 行，完整重复 0，业务键唯一。
- **两批财报**：单位不明各 2 行；资产负值各 3 行；员工数异常各 4 行；会计恒等式异常第一批 1、第二批 3；完整重复各 6 行（本步保留业务行）。
- **修改**：首轮运行“单位不明 0 行”与诊断不符，原因是 `is_in` 对 null 返回 null。改为 `.fill_null(False)` 后为每批 2 行，与诊断一致。

## 检查 4　拼接、连接与指标

- **拼接**：6680 行 → 去重后 5025 份报告；`report_id` 与企业年度键唯一。
- **连接**：连接前后行数均为 5025；未匹配登记 11 行、未匹配属性 58 行；企业总数 1000。
- **保存读回**：`firm_year_panel.csv` 5025×16、`firm_year_metrics.csv` 5025×20，读回一致。
- **同比抽查**：用 `report_year−1` 校验，避免缺期误用上一条记录。

## 检查 5　HTML 报告核对

- **生成**：依据 `outputs/report_data.json` 生成 `outputs/企业经营分析报告.html`，4 个 section、2 张简表。
- **一致性**：`scripts/verify_report.py` 核对收入均值、中位数、利润率均值、两种行业利润率、两种样本差额共 7 项，全部 OK。
- **可打开性**：文件 6459 字节，以 `<!DOCTYPE html>` 开头，结构完整。

## 检查 6　最终复跑与清理

- **复跑**：重启内核从头顺序运行 12 个代码单元格，全部 `status=ok`。
- **输出文件**：`distribution.png`、`sample_comparison.png`、两个 CSV、`input-summary.md`、`report_data.json`、HTML 报告齐全。
- **清理**：移除 `_diagnose*.py/.txt`、`_test_*.py/.log`、`_check_outputs.*`、`_claude_rules.txt`、`_tables.txt` 与课件解压副本 `_04-3-ref/`。

## 检查 7　迭代经验整理与保存（CODEBUDDY.md 第 6 节）

- `notes/task-brief.md`：五栏齐全（目标/上下文/约束/验证/输出）。
- `notes/plan.md`：30 项已勾选，2 项待 GitHub 推送；含停止条件。
- `notes/ai-interactions.md`：8 条交互记录，含关键提问、AI 输出要点与人工核对结论。
- `notes/check-log.md`：本文件，7 组检查，写清变化、依据与证据。
- `notes/lessons.md`：7 条可复用经验；原 5 条“待验证”已按实际验证更新，新增校准经验 6、7。
- `logs/run-log.md`：实际命令输出与 5 项失败记录，保留报错原文与修正方式。

## 检查 8　交付要求核对（CODEBUDDY.md 第 1、7、8 节）

- 代码单元格 15 个，全部含实际输出与执行计数，无报错输出（重启内核顺序运行）。
- HTML 报告 4616 字符，DOCTYPE 正确、4 个 section、2 张简表；7 项数值与 Notebook 一致。
- README 含复跑方法。
- `git ls-files` 实际跟踪 47 个文件：`data/` 未跟踪、课件未跟踪，符合“不上传数据与课件”。
- 任务口径（一行定义、观测键、report_year、万元/小数单位、根目录启动）与完成说明见 Notebook `completion-notes`。

## 待办

- 推送 GitHub：需要仓库地址与本人 Git 身份（当前为单次临时身份）。
