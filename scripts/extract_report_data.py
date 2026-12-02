"""从 Notebook 实际输出与已保存结果表提取 HTML 报告所需数值，写入 JSON。"""
import json
from pathlib import Path
import polars as pl

ROOT = Path(".")
OUT = ROOT / "outputs"
metrics = pl.read_csv(OUT / "firm_year_metrics.csv", infer_schema_length=0)

# 六年合并分布
dist = {}
for c, label in [("revenue", "营业收入"), ("profit_margin", "利润率")]:
    s = metrics.get_column(c).cast(pl.Float64, strict=False).drop_nulls()
    dist[label] = {
        "有效记录数": s.len(),
        "均值": round(s.mean(), 4),
        "中位数": round(s.median(), 4),
        "样本标准差": round(s.std(ddof=1), 4),
        "最小值": round(s.min(), 4),
        "最大值": round(s.max(), 4),
    }

# 行业利润率算法对比：2020 制造业
valid = metrics.filter(
    (pl.col("profit_margin").cast(pl.Float64, strict=False).is_not_null())
    & (pl.col("industry").is_not_null())
)
g = valid.filter((pl.col("report_year").cast(pl.Int64) == 2020) & (pl.col("industry") == "制造业"))
rev = g.get_column("revenue").cast(pl.Float64, strict=False).sum()
profit = g.get_column("net_profit").cast(pl.Float64, strict=False).sum()
algo = {
    "年度": 2020,
    "行业": "制造业",
    "企业数": g.height,
    "算术平均利润率": round(g.get_column("profit_margin").cast(pl.Float64, strict=False).mean(), 4),
    "汇总比率利润率": round(profit / rev, 4),
    "净利润合计": round(profit, 2),
    "营业收入合计": round(rev, 2),
}
algo["差额"] = round(algo["算术平均利润率"] - algo["汇总比率利润率"], 4)

# 样本范围：2020→2021
revv = metrics.filter(pl.col("revenue").cast(pl.Float64, strict=False).is_not_null())
def year_mean(y):
    d = revv.filter(pl.col("report_year").cast(pl.Int64) == y)
    return d.height, d.get_column("revenue").cast(pl.Float64, strict=False).mean()
n20, m20 = year_mean(2020)
n21, m21 = year_mean(2021)
ids20 = set(revv.filter(pl.col("report_year").cast(pl.Int64) == 2020).get_column("firm_id").to_list())
ids21 = set(revv.filter(pl.col("report_year").cast(pl.Int64) == 2021).get_column("firm_id").to_list())
common = ids20 & ids21
b20 = revv.filter((pl.col("report_year").cast(pl.Int64) == 2020) & (pl.col("firm_id").is_in(common))).get_column("revenue").cast(pl.Float64, strict=False).mean()
b21 = revv.filter((pl.col("report_year").cast(pl.Int64) == 2021) & (pl.col("firm_id").is_in(common))).get_column("revenue").cast(pl.Float64, strict=False).mean()
sample = {
    "年份对": "2020→2021",
    "全样本_上年企业数": n20,
    "全样本_本年企业数": n21,
    "全样本_上年均值": round(m20, 2),
    "全样本_本年均值": round(m21, 2),
    "全样本_均值差额": round(m21 - m20, 2),
    "平衡样本_共同企业数": len(common),
    "平衡样本_上年均值": round(b20, 2),
    "平衡样本_本年均值": round(b21, 2),
    "平衡样本_均值差额": round(b21 - b20, 2),
}

data = {"分布": dist, "行业算法": algo, "样本范围": sample}
path = OUT / "report_data.json"
path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(path.read_text(encoding="utf-8"))
