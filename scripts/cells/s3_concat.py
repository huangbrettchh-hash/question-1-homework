# ===== 第 3 小题 第一步：上下拼接两批财报并去重 =====
fin_all = pl.concat([fin1, fin2], how="vertical")
print(f"拼接后行数：{fin_all.height}")

dup_all = fin_all.filter(pl.struct(fin_all.columns).is_duplicated())
print(f"完整重复记录涉及的行数：{dup_all.height}")
print("完整重复记录前 10 行：")
display(dup_all.head(10))

fin_dedup = fin_all.unique(subset=fin_all.columns)
print(f"删除完全一致副本后报告数：{fin_dedup.height}")

dup_report = fin_dedup.filter(col("report_id").is_duplicated())
print(f"\n【report_id 唯一性】重复行数：{dup_report.height}")
if dup_report.height:
    display(dup_report.head(20))
    raise ValueError("report_id 不唯一，停止关联并核查来源。")

dup_key = fin_dedup.filter(pl.struct(["firm_id", "report_year"]).is_duplicated())
print(f"【企业年度键唯一性】firm_id + report_year 重复行数：{dup_key.height}")
if dup_key.height:
    display(dup_key.head(20))
    raise ValueError("同键多行且无版本依据，停止关联，不得任取一行。")
print(f"通过：report_id 与企业年度键均唯一，共 {fin_dedup.height} 份报告。")
