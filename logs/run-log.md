# 命令输出与完整报错记录

> 保留关键命令的实际输出与失败记录，不以成功日志覆盖失败过程。完整 Notebook 运行输出保存在 `第一题-企业经营分析.ipynb`。

## 1. 环境与依赖

```
$ python -c "import polars, openpyxl, matplotlib; print(polars.__version__)"
polars 2.0.0
openpyxl 3.1.5
matplotlib 3.10.1
Python 3.13.2
```

## 2. 失败记录与修正（原始报错保留）

- **失败 1**：`pl.read_excel` 默认引擎需要 `fastexcel`，未安装。
  ```
  ModuleNotFoundError: required package 'fastexcel' not found.
  ```
  修正：改用 `engine="openpyxl"`，已装入 3.1.5。

- **失败 2**：polars 2.0 的字符串转浮点方法名不同。
  ```
  AttributeError: 'ExprStringNameSpace' object has no attribute 'parse_float'
  AttributeError: 'StringNameSpace' object has no attribute 'to_float'
  ```
  修正：改用 `cast(pl.Float64, strict=False)`。

- **失败 3**：Series 无 `height` 属性。
  ```
  AttributeError: 'Series' object has no attribute 'height'
  ```
  修正：改用 `len()`。

- **失败 4**：首轮清洗“单位不明 0 行”，与预诊断的每批 2 行不符。原因：`is_in` 对 null 返回 null，`filter(~null)` 匹配不到。
  修正：`known_unit = unit_e.is_in(...).fill_null(False)`，修复后每批 2 行。

- **失败 5**：校准发现连接代码只核对行数、未核对收入合计；读回只核对行列数、未核对关键数值。关键词核对一度误判为通过。
  修正：补 `before_rev_sum`/`after_rev_sum` 对照与读回 `revenue`/`profit_margin` 核对，见 `033df3f`。

## 3. 关键成功输出

### 规则理解小任务
```
读取 data/enterprise_registry.csv，字段 5 个，998 行
摘要保存到 outputs/input-summary.md，原始文件未覆盖
```

### 清洗与连接
```
登记表 998 行；年度属性表 5244 行；firm_id 与业务键唯一
两批财报单位不明各 2 行；资产负值各 3 行；员工异常各 4 行；恒等式异常第一批 1、第二批 3
拼接 6680 → 去重 5025 份报告；report_id 与企业年度键唯一
连接前收入合计：32,364,139.87 万元　连接后收入合计：32,364,139.87 万元
未匹配登记 11 行；未匹配属性 58 行
读回企业年度表 5025×16，收入合计一致
```

### 指标与报告
```
有效记录数：利润率 4707、资产负债率 4960、人均营收 4799、同比 3572
读回指标表 5025×20，利润率均值 0.082456 一致
HTML 报告 7 项数值核对全部 OK
```

### 单位核对
```
元 109889900 → 10,988.99 万元
万元 1464.92 → 1,464.92 万元
百万元 96.8731 → 9,687.31 万元
单位不明 4 行，五项金额非空数均为 0
```

## 4. 最终复跑

```
$ python scripts/run_notebook.py
12 个代码单元格全部 status=ok
Notebook 已保存实际输出
```
