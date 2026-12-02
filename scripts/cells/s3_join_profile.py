# ===== 第 3 小题 第三步：左连接企业年度属性 =====
PROF_COLS = ["firm_id", "report_year", "industry", "district", "enterprise_type"]
prof_flag = prof_clean.select(PROF_COLS).with_columns(pl.lit(True).alias("_profile_matched"))

before = panel_r.height
before_rev_sum = panel_r.get_column("revenue").sum()
panel = panel_r.join(prof_flag, on=["firm_id", "report_year"], how="left", validate="m:1")
after = panel.height
after_rev_sum = panel.get_column("revenue").sum()
print(f"连接前行数：{before}　连接后行数：{after}")
print(f"连接前收入合计：{before_rev_sum:,.2f} 万元　连接后收入合计：{after_rev_sum:,.2f} 万元")
if before != after:
    raise ValueError("连接年度属性后行数改变，停止并检查连接关系。")
if before_rev_sum != after_rev_sum:
    raise ValueError("连接年度属性后收入合计改变，停止并检查连接关系。")

dup_panel_key = panel.filter(pl.struct(["firm_id", "report_year"]).is_duplicated())
print(f"企业年度键重复行数：{dup_panel_key.height}")
if dup_panel_key.height:
    display(dup_panel_key.head(20))
    raise ValueError("企业年度键不唯一，停止。")

unmatched_prof = panel.filter(col("_profile_matched").is_null())
print(f"未匹配年度属性的记录数：{unmatched_prof.height}")
if unmatched_prof.height:
    display(unmatched_prof.select(["firm_id", "report_year", "report_id"]).head(10))

panel = panel.drop("_profile_matched")
firm_count = panel.get_column("firm_id").n_unique()
print(f"\n企业总数：{firm_count}")
print(f"企业年度记录数：{panel.height}")
print("\n=== 企业年度表前 10 行 ===")
display(panel.head(10))

out_path = OUTPUT / "firm_year_panel.csv"
panel.write_csv(out_path)
back = pl.read_csv(out_path, infer_schema_length=0)
print(f"\n已保存：{out_path}")
print(f"读回检查：行数={back.height}，列数={back.width}，原表行数={panel.height}，列数={panel.width}")
if back.height != panel.height or back.width != panel.width:
    raise ValueError("企业年度表读回不一致，停止。")
back_sum = back.get_column("revenue").cast(pl.Float64, strict=False).sum()
print(f"关键数值核对：收入合计 原表={after_rev_sum:,.2f} 万元，读回={back_sum:,.2f} 万元")
if abs(back_sum - after_rev_sum) > 0.01:
    raise ValueError("企业年度表读回收入合计不一致，停止。")
print("通过：读回行列数与关键数值均一致。")
