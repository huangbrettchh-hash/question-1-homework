# ===== 第 6 小题 第二步：相邻年份平均营业收入的两种样本范围 =====
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

rev_valid = metrics.filter(col("revenue").is_not_null())
years = sorted(rev_valid.get_column("report_year").unique().to_list())
rows = []
for prev_y, cur_y in zip(years[:-1], years[1:]):
    full_prev = rev_valid.filter(col("report_year") == prev_y)
    full_cur = rev_valid.filter(col("report_year") == cur_y)
    common_ids = set(full_prev.get_column("firm_id").to_list()) & set(full_cur.get_column("firm_id").to_list())
    bal_prev = full_prev.filter(col("firm_id").is_in(common_ids))
    bal_cur = full_cur.filter(col("firm_id").is_in(common_ids))
    rows.append({
        "年份对": f"{prev_y}→{cur_y}",
        "本年份": cur_y,
        "全样本_上年企业数": full_prev.height,
        "全样本_本年企业数": full_cur.height,
        "全样本_上年均值": full_prev.get_column("revenue").mean(),
        "全样本_本年均值": full_cur.get_column("revenue").mean(),
        "全样本_均值差额": full_cur.get_column("revenue").mean() - full_prev.get_column("revenue").mean(),
        "平衡样本_共同企业数": len(common_ids),
        "平衡样本_上年均值": bal_prev.get_column("revenue").mean(),
        "平衡样本_本年均值": bal_cur.get_column("revenue").mean(),
        "平衡样本_均值差额": bal_cur.get_column("revenue").mean() - bal_prev.get_column("revenue").mean(),
    })

compare = pl.DataFrame(rows)
print("=== 相邻年份平均营业收入：全样本 vs 平衡样本（单位：万元） ===")
display(compare)

fig, ax = plt.subplots(figsize=(9, 5))
x = range(len(compare))
ax.plot(x, compare.get_column("全样本_均值差额"), marker="o", label="全样本")
ax.plot(x, compare.get_column("平衡样本_均值差额"), marker="s", label="平衡样本")
ax.set_xticks(list(x))
ax.set_xticklabels(compare.get_column("年份对").to_list())
ax.axhline(0, color="gray", linewidth=0.8)
ax.set_ylabel("本年平均营业收入 − 上年平均营业收入（万元）")
ax.set_title("相邻年份平均营业收入差额：全样本与平衡样本比较")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
fig_path = OUTPUT / "sample_comparison.png"
fig.savefig(fig_path, dpi=150)
print(f"\n图表已保存：{fig_path}")
plt.show()

# 选差额差异最大的一年说明
diff_gap = (compare.get_column("全样本_均值差额") - compare.get_column("平衡样本_均值差额")).abs()
idx = diff_gap.arg_max()
print("\n=== 样本范围影响最大的一年 ===")
display(compare.slice(idx, 1))
