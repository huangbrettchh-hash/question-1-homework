# ---------- 第三步（续）：第二批财务报告 ----------
F2_PATH = DATA / "financial_batch_2.xlsx"
fin2 = clean_financial(F2_PATH, excel=True)

print("\n=== 第二批清洗后前 10 行 ===")
display(fin2.head(10))
print(f"第二批清洗后记录数（含业务行）：{fin2.height}")
