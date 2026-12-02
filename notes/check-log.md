# 人工检查与修改记录

> 每次改动写清：数据发生了什么变化、为什么允许改、哪份证据支持。失败记录与修改过程保留，不覆盖。

## 检查 1　CodeBuddy 对规则文件的理解验证

- **目的**：确认 CodeBuddy 读取的是本项目的 `CODEBUDDY.md`，并准确理解目录结构与项目规则。
- **方法**：先让其复述目录结构与关键规则，再交一个小任务（读取输入、统计字段与行数、结果另存指定位置），核对实际文件与输入是否变化。
- **复述核对**：
  - 目录：根目录含 Notebook、`data/`、`outputs/`、`scripts/`、`references/`、`notes/`、`logs/`；`data/` 只读且不上传。
  - 规则：按 04-3 七步处理；四步清洗顺序；占位符统一缺失不填补；单位统一万元；同键冲突不任取一行；连接后核对行数与未匹配；销售同比用相邻上一年度；经验写入 `notes/lessons.md`。
- **小任务验证**：见下方“验证任务执行结果”，核对实际输出位置与原始文件状态。

## 验证任务执行结果

- **小任务**：读取 `data/enterprise_registry.csv`，统计字段与行数，摘要保存到 `outputs/input-summary.md`。
- **实际结果**：读取 `data/enterprise_registry.csv`，5 个字段（`firm_id, firm_name, established_date, exit_date, published_date`），998 行；摘要保存到 `outputs/input-summary.md`；原始文件仅以只读方式读入，未被覆盖。
- **依据**：`outputs/input-summary.md`（含字段、行数与原始文件前 16 字节 hex `6669726d5f69642c6669726d5f6e616d`）；命令行输出显示保存路径正确。

## 后续检查（按小题追加）

- 第 2 小题：（待填）
- 第 3 小题：（待填）
- 第 4 小题：（待填）
- 第 5 小题：（待填）
- 第 6 小题：（待填）
- 第 7 小题：（待填）
