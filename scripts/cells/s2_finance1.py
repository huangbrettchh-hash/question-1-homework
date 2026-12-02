# ---------- 财报清洗公共规则 ----------
AMOUNT_COLS = ["revenue", "net_profit", "assets", "liabilities", "equity"]
UNIT_FACTOR = {"元": 0.0001, "万元": 1.0, "百万元": 100.0}

def parse_amount(name: str) -> pl.Expr:
    """去货币符号与千分位、括号负数转负，再转数值。"""
    s = col(name).cast(pl.Utf8).str.strip_chars()
    s = s.str.replace_all("[¥￥,]", "")
    s = s.str.replace(r"^\((.*)\)$", "-$1")
    return s.cast(pl.Float64, strict=False)

def clean_financial(path: Path, excel: bool = False) -> pl.DataFrame:
    raw = read_as_text(path, excel=excel)
    print(f"\n=== 读入诊断：{path.name} ===")
    print(f"行列数：{raw.shape[0]} 行 × {raw.shape[1]} 列")
    display(raw.head(10))
    print("字段类型：", raw.schema)
    report_missing(raw, f"{path.name} 读入时")

    # 整理文本
    df = clean_text_table(raw, raw.columns)

    # 转换类型：report_year
    year_parsed = col("report_year").cast(pl.Int64, strict=False)
    bad_year = df.filter(~missing_expr("report_year") & year_parsed.is_null())
    print(f"\n【无法转换为整数的非空年份原值】{bad_year.height} 行")
    if bad_year.height:
        display(bad_year.select(["firm_id", "report_year", "report_id"]).head(10))
    df = df.with_columns(year_parsed.alias("report_year"))

    # 转换类型：金额与员工数，列出非空但无法转换的原值
    for c in AMOUNT_COLS + ["employees"]:
        parsed = parse_amount(c) if c in AMOUNT_COLS else (
            col(c).cast(pl.Utf8).str.strip_chars().cast(pl.Float64, strict=False)
        )
        bad = df.filter(~missing_expr(c) & parsed.is_null())
        print(f"【无法转换为数值的非空原值】{c}：{bad.height} 行")
        if bad.height:
            display(bad.select(["firm_id", "report_year", "report_id", c]).head(10))
        df = df.with_columns(parsed.alias(c))

    # 单位换算：统一为万元；单位不明时五项金额全缺失
    unit_e = col("amount_unit")
    known_unit = unit_e.is_in(list(UNIT_FACTOR)).fill_null(False)
    factor = (pl.when(unit_e == "元").then(0.0001)
              .when(unit_e == "百万元").then(100.0)
              .otherwise(1.0))
    unknown = df.filter(~known_unit)
    print(f"\n【单位不明或无法确认】{unknown.height} 行")
    if unknown.height:
        display(unknown.select(["firm_id", "report_year", "report_id", "amount_unit"] + AMOUNT_COLS).head(10))
    df = df.with_columns([(col(c) * factor).alias(c) for c in AMOUNT_COLS])
    df = df.with_columns([
        pl.when(known_unit).then(col(c)).otherwise(pl.lit(None, dtype=pl.Float64)).alias(c)
        for c in AMOUNT_COLS
    ])

    # 取值合法性：收入/资产/负债不得为负；员工数须为非负整数
    for c in ["revenue", "assets", "liabilities"]:
        bad = df.filter(col(c).is_not_null() & (col(c) < 0))
        print(f"【取值不符】{c} < 0：{bad.height} 行")
        if bad.height:
            display(bad.select(["firm_id", "report_year", "report_id", c]).head(10))
        df = df.with_columns(
            pl.when(col(c).is_not_null() & (col(c) < 0))
            .then(pl.lit(None, dtype=pl.Float64)).otherwise(col(c)).alias(c)
        )
    emp_bad = col("employees").is_not_null() & ((col("employees") < 0) | (col("employees") % 1 != 0))
    bad_emp = df.filter(emp_bad)
    print(f"【取值不符】employees 非非负整数：{bad_emp.height} 行")
    if bad_emp.height:
        display(bad_emp.select(["firm_id", "report_year", "report_id", "employees"]).head(10))
    df = df.with_columns(
        pl.when(emp_bad).then(pl.lit(None, dtype=pl.Float64)).otherwise(col("employees")).alias("employees")
    )

    # 会计恒等式：差额绝对值 > 0.03 万元时三项记缺失并列核查
    have_all = col("assets").is_not_null() & col("liabilities").is_not_null() & col("equity").is_not_null()
    diff = (col("assets") - col("liabilities") - col("equity")).abs()
    df = df.with_columns(diff.alias("_identity_diff"))
    bad_identity = df.filter(have_all & (col("_identity_diff") > 0.03))
    print(f"\n【会计恒等式异常】差额 > 0.03 万元：{bad_identity.height} 行")
    if bad_identity.height:
        display(bad_identity.select(
            ["firm_id", "report_year", "report_id", "amount_unit",
             "assets", "liabilities", "equity", "_identity_diff"]
        ).head(10))
    df = df.with_columns([
        pl.when(have_all & (col("_identity_diff") > 0.03))
        .then(pl.lit(None, dtype=pl.Float64)).otherwise(col(c)).alias(c)
        for c in ["assets", "liabilities", "equity"]
    ]).drop("_identity_diff")

    # 重复与键：本步保留所有业务行，仅展示检查
    report_dup(df)
    report_dup(df, ["report_id"])
    report_dup(df, ["firm_id", "report_year"])
    print("本步保留所有业务行；两批财报的跨批去重在第 3 小题统一处理。")

    return df

# ---------- 第三步：第一批财务报告 ----------
F1_PATH = DATA / "financial_batch_1.csv"
fin1 = clean_financial(F1_PATH)

print("\n=== 第一批清洗后前 10 行 ===")
display(fin1.head(10))
print(f"第一批清洗后记录数（含业务行）：{fin1.height}")
