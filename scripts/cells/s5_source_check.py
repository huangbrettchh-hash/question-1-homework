# ===== 第 5 小题 第三步：抽查亏损报告与营业收入最高报告 =====
f1_raw = read_as_text(DATA / "financial_batch_1.csv").with_columns(pl.lit("financial_batch_1.csv").alias("来源文件"))
f2_raw = read_as_text(DATA / "financial_batch_2.xlsx", excel=True).with_columns(pl.lit("financial_batch_2.xlsx").alias("来源文件"))
raw_all = pl.concat([f1_raw, f2_raw], how="vertical")

loss_report = metrics.filter(col("net_profit") < 0).sort("revenue").head(1)
top_report = metrics.filter(col("revenue").is_not_null()).sort("revenue", descending=True).head(1)

for title, sample in [("亏损报告", loss_report), ("营业收入最高报告", top_report)]:
    rid = sample.get_column("report_id")[0]
    src = raw_all.filter(col("report_id") == rid)
    print(f"\n=== {title} ===")
    print(f"report_id：{rid}")
    print("原始记录（文件名、报告编号、营业收入原值与单位、净利润原值）：")
    display(src.select(["来源文件", "report_id", "amount_unit", "revenue", "net_profit"]))
    print("清洗后数值（万元）：")
    display(sample.select(["firm_id", "report_year", "report_id", "amount_unit", "revenue", "net_profit"]))

print("\n处理决定：两份报告均保留。亏损和营业收入高本身不是删除理由；原值与单位按 amount_unit 换算为万元后参与分析。")
