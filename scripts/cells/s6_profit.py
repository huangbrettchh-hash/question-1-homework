# ===== 第 6 小题 第一步：行业利润率两种算法比较 =====
# 按年度与已知行业分组，仅使用利润率有效的同一批企业。
valid_profit = metrics.filter(
    col("profit_margin").is_not_null()
    & col("industry").is_not_null()
)
grouped = valid_profit.group_by(["report_year", "industry"]).agg([
    pl.col("firm_id").n_unique().alias("企业数"),
    pl.col("profit_margin").mean().alias("算术平均利润率"),
    (pl.col("net_profit").sum() / pl.col("revenue").sum()).alias("汇总比率利润率"),
    pl.col("net_profit").sum().alias("净利润合计"),
    pl.col("revenue").sum().alias("营业收入合计"),
]).with_columns(
    (col("算术平均利润率") - col("汇总比率利润率")).alias("差额")
).sort(["report_year", "industry"])

print("=== 各年度、行业两种利润率算法（仅已知行业、利润率有效） ===")
display(grouped)

# 选差异最大的一组说明
worst = grouped.filter(col("差额").abs() == col("差额").abs().max()).head(1)
year0 = worst.get_column("report_year")[0]
ind0 = worst.get_column("industry")[0]
print(f"\n=== 差异最大组：{year0} 年 {ind0} ===")
display(worst)
detail = valid_profit.filter(
    (col("report_year") == year0) & (col("industry") == ind0)
).select([
    "firm_id", "revenue", "net_profit", "profit_margin"
]).sort("revenue", descending=True)
print("组内企业明细（按营业收入降序）：")
display(detail)
