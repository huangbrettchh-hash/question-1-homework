# ===== 第 3 小题 第二步：左连接企业登记信息 =====
REG_COLS = ["firm_id", "firm_name", "established_date", "exit_date"]
reg_small = reg_clean.select(REG_COLS)

before = fin_dedup.height
before_rev_sum = fin_dedup.get_column("revenue").sum()
panel_r = fin_dedup.join(reg_small, on="firm_id", how="left", validate="m:1")
after = panel_r.height
after_rev_sum = panel_r.get_column("revenue").sum()
print(f"连接前行数：{before}　连接后行数：{after}")
print(f"连接前收入合计：{before_rev_sum:,.2f} 万元　连接后收入合计：{after_rev_sum:,.2f} 万元")
if before != after:
    raise ValueError("连接登记信息后行数改变，停止并检查连接关系。")
if before_rev_sum != after_rev_sum:
    raise ValueError("连接登记信息后收入合计改变，停止并检查连接关系。")
print("通过：连接未增加或减少财报行数，收入合计一致。")

unmatched_reg = panel_r.filter(col("firm_name").is_null())
print(f"\n未匹配登记信息的报告数：{unmatched_reg.height}")
if unmatched_reg.height:
    display(unmatched_reg.select(["firm_id", "report_year", "report_id"]).head(10))
    print("未匹配企业：", sorted(unmatched_reg.get_column("firm_id").unique().to_list()))
else:
    print("全部报告均匹配到登记信息。")
