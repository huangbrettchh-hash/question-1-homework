from IPython.display import display

# ---------- 第 2 小题公共工具（后续步骤复用） ----------
HW_MAP = {chr(0xFF01 + i): chr(0x21 + i) for i in range(94)}
HW_MAP["\u3000"] = " "

def read_as_text(path: Path, excel: bool = False) -> pl.DataFrame:
    """按文本读入，保留原始格式以便诊断。"""
    if excel:
        return pl.read_excel(path, sheet_name="data", engine="openpyxl", infer_schema_length=0)
    return pl.read_csv(path, infer_schema_length=0, encoding="utf-8")

def missing_expr(name: str) -> pl.Expr:
    """统一识别 null、空白文本与占位符。"""
    s = col(name).cast(pl.Utf8).str.strip_chars().str.to_lowercase()
    return col(name).is_null() | s.is_in(BLANK_TEXT)

def norm_text(name: str) -> pl.Expr:
    """去首尾空白、全角转半角，占位符转 null。"""
    s = (col(name).cast(pl.Utf8)
         .map_elements(lambda x: x.translate(HW_MAP) if x is not None else None,
                       return_dtype=pl.Utf8)
         .str.strip_chars())
    low = s.str.to_lowercase()
    return pl.when(low.is_in(BLANK_TEXT)).then(pl.lit(None, dtype=pl.Utf8)).otherwise(s)

def clean_text_table(df: pl.DataFrame, text_cols: list[str]) -> pl.DataFrame:
    return df.with_columns([norm_text(c).alias(c) for c in text_cols if c in df.columns])

def report_missing(df: pl.DataFrame, title: str) -> None:
    print(f"\n【{title}】各列缺失数（null + 占位符）：")
    for c in df.columns:
        print(f"  {c:22s} {df.filter(missing_expr(c)).height:5d}")

def report_dup(df: pl.DataFrame, keys: list[str] | None = None) -> pl.DataFrame:
    cols = keys if keys else df.columns
    dup = df.filter(pl.struct(cols).is_duplicated())
    label = "完整重复" if not keys else f"同键 {keys}"
    print(f"\n【{label}】行数（含全部副本）：{dup.height}")
    if dup.height:
        display(dup.head(10))
    return dup

# ---------- 第一步：清洗企业登记表 ----------
REG_PATH = DATA / "enterprise_registry.csv"
reg_raw = read_as_text(REG_PATH)

print("=== 读入诊断：企业登记表 ===")
print(f"文件：{REG_PATH.name}   行列数：{reg_raw.shape[0]} 行 × {reg_raw.shape[1]} 列")
display(reg_raw.head(10))
print("字段类型：", reg_raw.schema)
report_missing(reg_raw, "读入时")

# 整理文本
REG_TEXT = ["firm_id", "firm_name", "established_date", "exit_date", "published_date"]
reg_clean = clean_text_table(reg_raw, REG_TEXT)
print("\n=== 整理文本后前 10 行 ===")
display(reg_clean.head(10))

# 转换类型：三个日期列，列出非空但无法转换的原值
for c in ["established_date", "exit_date", "published_date"]:
    parsed = col(c).str.to_date("%Y-%m-%d", strict=False)
    bad = reg_clean.filter(~missing_expr(c) & parsed.is_null())
    print(f"\n【无法转换为日期的非空原值】{c}：{bad.height} 行")
    if bad.height:
        display(bad.select(["firm_id", c]).head(10))
    reg_clean = reg_clean.with_columns(parsed.alias(c))

# 日期逻辑：公布日期早于成立日期时记缺失
date_conflict = reg_clean.filter(
    col("published_date").is_not_null()
    & col("established_date").is_not_null()
    & (col("published_date") < col("established_date"))
)
print(f"\n【日期逻辑】公布日期早于成立日期：{date_conflict.height} 行")
if date_conflict.height:
    display(date_conflict)
    reg_clean = reg_clean.with_columns(
        pl.when(col("published_date") < col("established_date"))
        .then(pl.lit(None, dtype=pl.Date))
        .otherwise(col("published_date"))
        .alias("published_date")
    )
else:
    print("未发现此类记录，保留全部公布日期。")

# 重复与键
report_dup(reg_clean)
reg_clean = reg_clean.unique(subset=reg_clean.columns)
print(f"去重后记录数：{reg_clean.height}")

bad_key = reg_clean.filter(missing_expr("firm_id") | col("firm_id").is_duplicated())
print(f"\n【键检查】firm_id 空值或重复：{bad_key.height} 行")
if bad_key.height:
    display(bad_key)
    raise ValueError("登记表 firm_id 非空唯一检查失败，停止关联并核查来源。")
print(f"通过：firm_id 非空且唯一，共 {reg_clean.height} 家企业。")

print("\n=== 清洗后前 10 行 ===")
display(reg_clean.head(10))
print(f"清洗后记录数：{reg_clean.height}")
