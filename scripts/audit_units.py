"""核对所有金额单位是否都按规则换算为万元。"""
from pathlib import Path
import polars as pl

col = pl.col
metrics = pl.read_csv("outputs/firm_year_metrics.csv", infer_schema_length=0)
for unit in ["元", "万元", "百万元"]:
    rows = metrics.filter((col("amount_unit") == unit) & col("revenue").cast(pl.Float64, strict=False).is_not_null())
    v = rows.get_column("revenue").cast(pl.Float64, strict=False)
    print(f"单位={unit}: {rows.height} 行有效收入, 范围 {v.min():,.2f} ~ {v.max():,.2f} 万元")

unknown = metrics.filter(col("amount_unit").is_null())
print(f"\n单位不明行数: {unknown.height}")
print("单位不明行的五项金额是否全为缺失:")
for c in ["revenue", "net_profit", "assets", "liabilities", "equity"]:
    nonnull = unknown.filter(col(c).cast(pl.Float64, strict=False).is_not_null()).height
    print(f"  {c:12s} 非空数 = {nonnull}")

# 抽查每种单位各一条：原始值 -> 清洗值
f1 = pl.read_csv("data/financial_batch_1.csv", infer_schema_length=0)
f2 = pl.read_excel("data/financial_batch_2.xlsx", sheet_name="data", engine="openpyxl", infer_schema_length=0)
raw = pl.concat([f1, f2])
print("\n各单位抽查（原始值 → 清洗后万元）：")
for unit in ["元", "万元", "百万元"]:
    src = raw.filter((col("amount_unit") == unit) & col("revenue").str.contains(r"^\d")).head(1)
    rid = src.get_column("report_id")[0]
    orig = src.get_column("revenue")[0]
    clean = metrics.filter(col("report_id") == rid).get_column("revenue").cast(pl.Float64, strict=False)[0]
    print(f"  {unit}: report_id={rid}, 原值={orig}, 清洗后={clean:,.2f} 万元")
