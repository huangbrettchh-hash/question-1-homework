# ===== 第 4 小题：计算四项经营指标 =====
# 同比必须用同一企业相邻上一年度的收入：先按企业与报告年度排序，再用 shift 取上一条，
# 并额外验证年份差恰为 1，避免缺期时误用更早年度。
panel_sorted = panel.sort(["firm_id", "report_year"])
with_prev = panel_sorted.with_columns([
    col("revenue").shift(1).over("firm_id").alias("_prev_revenue"),
    col("report_year").shift(1).over("firm_id").alias("_prev_year"),
])

metrics = with_prev.with_columns([
    pl.when(col("revenue") > 0)
      .then(col("net_profit") / col("revenue"))
      .otherwise(None).alias("profit_margin"),
    pl.when(col("assets") > 0)
      .then(col("liabilities") / col("assets"))
      .otherwise(None).alias("debt_ratio"),
    pl.when(col("employees") > 0)
      .then(col("revenue") / col("employees"))
      .otherwise(None).alias("revenue_per_employee"),
    pl.when((col("_prev_year") == col("report_year") - 1) & (col("_prev_revenue") > 0))
      .then(col("revenue") / col("_prev_revenue") - 1)
      .otherwise(None).alias("revenue_yoy"),
]).drop(["_prev_revenue", "_prev_year"])

SHOW_COLS = [
    "firm_id", "report_year", "report_id",
    "revenue", "net_profit", "assets", "liabilities", "equity", "employees",
    "profit_margin", "debt_ratio", "revenue_per_employee", "revenue_yoy",
]
print("=== 含四项指标的前 10 行 ===")
display(metrics.select(SHOW_COLS).head(10))

print("\n=== 各指标有效记录数 ===")
for c in ["profit_margin", "debt_ratio", "revenue_per_employee", "revenue_yoy"]:
    print(f"{c:22s} {metrics.filter(col(c).is_not_null()).height:5d}")

# 抽查同比：年份差与上一年度收入核对
sample_yoy = metrics.filter(col("revenue_yoy").is_not_null()).head(5)
print("\n=== 同比增长率抽查（前 5 条有效记录） ===")
display(sample_yoy.select(["firm_id", "report_year", "revenue", "revenue_yoy"]))

out_path = OUTPUT / "firm_year_metrics.csv"
metrics.write_csv(out_path)
back = pl.read_csv(out_path, infer_schema_length=0)
print(f"\n已保存：{out_path}")
print(f"读回检查：行数={back.height}，列数={back.width}，原表={metrics.height}×{metrics.width}")
if back.height != metrics.height or back.width != metrics.width:
    raise ValueError("指标表读回不一致，停止。")
orig_margin_mean = metrics.get_column("profit_margin").mean()
back_margin_mean = back.get_column("profit_margin").cast(pl.Float64, strict=False).mean()
print(f"关键数值核对：利润率均值 原表={orig_margin_mean:.6f}，读回={back_margin_mean:.6f}")
if abs(orig_margin_mean - back_margin_mean) > 1e-6:
    raise ValueError("指标表读回关键数值不一致，停止。")
print("通过：读回行列数与关键数值均一致。")
