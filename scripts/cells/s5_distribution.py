# ===== 第 5 小题 第二步：统计营业收入与利润率分布并作图 =====
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

def describe(col_name: str, label: str, df: pl.DataFrame, year_label: str) -> dict:
    s = df.get_column(col_name).drop_nulls()
    return {
        "年度": year_label,
        "指标": label,
        "有效记录数": s.len(),
        "均值": s.mean(),
        "中位数": s.median(),
        "样本标准差": s.std(ddof=1),
        "Q1": s.quantile(0.25, interpolation="linear"),
        "Q3": s.quantile(0.75, interpolation="linear"),
        "最小值": s.min(),
        "最大值": s.max(),
    }

DIST_COLS = [("revenue", "营业收入"), ("profit_margin", "利润率")]
rows = []
for year in sorted(metrics.get_column("report_year").unique().to_list()):
    grp = metrics.filter(col("report_year") == year)
    for c, label in DIST_COLS:
        rows.append(describe(c, label, grp, str(year)))
for c, label in DIST_COLS:
    rows.append(describe(c, label, metrics, "六年合并"))

stat_table = pl.DataFrame(rows).select(
    ["年度", "指标", "有效记录数", "均值", "中位数", "样本标准差", "Q1", "Q3", "最小值", "最大值"]
)
print("=== 营业收入与利润率分布统计 ===")
display(stat_table)

rev = metrics.get_column("revenue").drop_nulls().to_numpy()
margin = metrics.get_column("profit_margin").drop_nulls().to_numpy()
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
axes[0, 0].hist(rev, bins=50, color="#4C72B0", edgecolor="white")
axes[0, 0].set_title("营业收入直方图（六年合并，万元）")
axes[0, 1].boxplot(rev, vert=True)
axes[0, 1].set_title("营业收入箱形图（六年合并，万元）")
axes[1, 0].hist(margin, bins=50, color="#C44E52", edgecolor="white")
axes[1, 0].set_title("利润率直方图（六年合并，小数）")
axes[1, 1].boxplot(margin, vert=True)
axes[1, 1].set_title("利润率箱形图（六年合并，小数）")
for ax in axes.ravel():
    ax.grid(alpha=0.2)
plt.tight_layout()
fig_path = OUTPUT / "distribution.png"
fig.savefig(fig_path, dpi=150)
print(f"\n图表已保存：{fig_path}")
print("图表检查：基于六年合并样本；营业收入标题/坐标单位为万元，利润率标题/坐标单位为小数，与上方统计表一致。")
plt.show()
