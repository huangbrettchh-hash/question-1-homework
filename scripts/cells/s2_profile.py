# ---------- 第二步：清洗企业年度属性表 ----------
PROF_PATH = DATA / "enterprise_profile.xlsx"
prof_raw = read_as_text(PROF_PATH, excel=True)

print("=== 读入诊断：企业年度属性表 ===")
print(f"文件：{PROF_PATH.name}   行列数：{prof_raw.shape[0]} 行 × {prof_raw.shape[1]} 列")
display(prof_raw.head(10))
print("字段类型：", prof_raw.schema)
report_missing(prof_raw, "读入时")

# 整理文本（行业、区县、企业类型缺失保持为空，由 norm_text 转为 null）
PROF_TEXT = ["firm_id", "report_year", "industry", "district", "enterprise_type"]
prof_clean = clean_text_table(prof_raw, PROF_TEXT)

# 转换类型：report_year 转整数
year_parsed = col("report_year").cast(pl.Int64, strict=False)
bad_year = prof_clean.filter(~missing_expr("report_year") & year_parsed.is_null())
print(f"\n【无法转换为整数的非空年份原值】{bad_year.height} 行")
if bad_year.height:
    display(bad_year.select(["firm_id", "report_year"]).head(10))
prof_clean = prof_clean.with_columns(year_parsed.alias("report_year"))

# 重复与键
report_dup(prof_clean)
prof_clean = prof_clean.unique(subset=prof_clean.columns)
print(f"去重后记录数：{prof_clean.height}")

bad_key = prof_clean.filter(
    missing_expr("firm_id")
    | missing_expr("report_year")
    | pl.struct(["firm_id", "report_year"]).is_duplicated()
)
print(f"\n【键检查】firm_id + report_year 空值或重复：{bad_key.height} 行")
if bad_key.height:
    display(bad_key)
    raise ValueError("年度属性表业务键检查失败，停止关联并核查来源。")
print(f"通过：业务键非空且唯一，共 {prof_clean.height} 条年度属性记录。")

print("\n=== 清洗后前 10 行 ===")
display(prof_clean.head(10))
print(f"清洗后记录数：{prof_clean.height}")
