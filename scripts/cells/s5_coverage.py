# ===== 第 5 小题 第一步：按年度统计覆盖、缺失与未匹配 =====
# 区分“未匹配到属性记录”与“已匹配记录中字段为空”：用匹配标记单独统计前者。
prof_keys = prof_clean.select(["firm_id", "report_year"]).with_columns(pl.lit(True).alias("_m"))
cov = panel.join(prof_keys, on=["firm_id", "report_year"], how="left")
cov = cov.with_columns([
    pl.when(col("firm_name").is_null()).then(1).otherwise(0).alias("_unmatched_reg"),
    pl.when(col("_m").is_null()).then(1).otherwise(0).alias("_unmatched_prof"),
]).drop("_m")

MISS_FIELDS = ["revenue", "net_profit", "assets", "liabilities", "equity", "employees", "industry"]
aggs = [
    pl.len().alias("记录数"),
    pl.col("firm_id").n_unique().alias("企业数"),
]
aggs += [pl.col(c).null_count().alias(f"{c}_缺失") for c in MISS_FIELDS]
aggs += [
    pl.col("_unmatched_reg").sum().alias("未匹配登记"),
    pl.col("_unmatched_prof").sum().alias("未匹配属性"),
]
coverage = cov.group_by("report_year").agg(aggs).sort("report_year")
print("=== 六年覆盖与缺失统计 ===")
display(coverage)

print(f"\n未匹配登记信息报告数（合计）：{cov.filter(col('_unmatched_reg') == 1).height}")
print(f"未匹配年度属性记录数（合计）：{cov.filter(col('_unmatched_prof') == 1).height}")
print("注：industry 缺失数统计的是已匹配记录中的字段空值，不含未匹配属性记录。")
