"""在第7小题代码单元格后插入四问文字作答（若已存在则更新）。"""
import json
from pathlib import Path

NB = Path("第一题-企业经营分析.ipynb")
CELL_ID = "q1-report-response"
TEXT = """**结合真实运行结果的四问解释**

1. **经营表现。** 六年合并的营业收入有效记录 4858 条，均值 6662.02 万元、中位数 3589.03 万元，均值明显大于中位数，最大值 595413.0 万元、最小值 0，样本标准差 19063.62 万元，说明营业收入呈明显右偏、少数企业收入极高。利润率有效记录 4707 条，均值 0.0825、中位数 0.0806，两者接近，但标准差 0.1698、最小 −0.5283、最大 2.5，说明多数企业利润率集中在均值附近，同时存在亏损与极高利润的极端值。

2. **指标算法。** 以 2020 年制造业为例（178 家企业），算术平均利润率为 0.0751，汇总比率利润率为 0.1180，后者高出约 4.29 个百分点。组内 E000157 营业收入 77960.75 万元、利润率 0.3248，收入与利润率都远高于多数企业；汇总比率按收入加权，被这类高收入高利润的企业拉高，而算术平均给每家企业相同权重，所以更低。

3. **样本范围。** 以 2020→2021 为例，全样本口径下 2020 年平均营业收入 6345.81 万元、2021 年 6330.95 万元，差额 −14.86 万元，结论为“略降”；平衡样本口径下，两年收入均有值的 687 家共同企业，2020 年均值 6353.99 万元、2021 年 6577.86 万元，差额 +223.88 万元，结论为“上升”。两种样本范围给出相反方向，说明新增或缺失收入的企业会改变平均值的结论。

4. **数据局限。** 按年度统计，营业收入每年缺失 20—39 条，行业缺失 19—40 条；共有 11 份报告未匹配登记信息、58 条记录未匹配年度属性；单位不明、资产为负、员工数异常和会计恒等式异常的记录已按规则将相关值记缺失但仍需回查来源。因此现有资料不足以精确估计这些企业的真实收入与利润，也不能把行业或样本均值差异直接解释为因果关系；结论只适用于当前教学样本中有效记录的分布与比较。
"""

nb = json.loads(NB.read_text(encoding="utf-8"))
idx = next(i for i, c in enumerate(nb["cells"]) if c.get("id") == "q1-report-code")
target = next((c for c in nb["cells"] if c.get("id") == CELL_ID), None)
if target is None:
    cell = {
        "cell_type": "markdown",
        "id": CELL_ID,
        "metadata": {},
        "source": TEXT.splitlines(keepends=True),
    }
    nb["cells"].insert(idx + 1, cell)
    print("inserted", CELL_ID)
else:
    target["source"] = TEXT.splitlines(keepends=True)
    print("updated", CELL_ID)
NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved", NB)
