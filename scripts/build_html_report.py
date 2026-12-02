"""依据 outputs/report_data.json 生成独立 HTML 分析报告。"""
import json
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "outputs"
data = json.loads((OUT / "report_data.json").read_text(encoding="utf-8"))
d = data["分布"]
a = data["行业算法"]
s = data["样本范围"]

rev, mar = d["营业收入"], d["利润率"]
ratio_pct = lambda x: f"{x*100:.2f}%"

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>企业经营分析 · 分析报告</title>
<style>
  :root {{ --ink:#1f2937; --muted:#6b7280; --line:#e5e7eb; --blue:#2563eb;
          --bg:#f8fafc; --card:#ffffff; --accent:#0f766e; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:"Microsoft YaHei","PingFang SC",system-ui,sans-serif;
          color:var(--ink); background:var(--bg); line-height:1.7; }}
  header {{ background:linear-gradient(120deg,#1e3a8a,#2563eb); color:#fff; padding:36px 24px; }}
  header .wrap {{ max-width:960px; margin:0 auto; }}
  h1 {{ margin:0 0 8px; font-size:28px; }}
  header p {{ margin:0; opacity:.9; }}
  main {{ max-width:960px; margin:24px auto 60px; padding:0 24px; }}
  section {{ background:var(--card); border:1px solid var(--line); border-radius:12px;
             padding:22px 26px; margin-bottom:20px; box-shadow:0 2px 8px rgba(0,0,0,.03); }}
  h2 {{ font-size:20px; margin:0 0 12px; padding-left:10px; border-left:4px solid var(--blue); }}
  h3 {{ font-size:16px; margin:18px 0 8px; color:var(--accent); }}
  table {{ width:100%; border-collapse:collapse; margin:12px 0; font-size:14px; }}
  th,td {{ border:1px solid var(--line); padding:9px 12px; text-align:right; }}
  th {{ background:#f1f5f9; font-weight:600; }}
  td:first-child,th:first-child {{ text-align:left; }}
  .note {{ background:#eff6ff; border-left:4px solid var(--blue); padding:12px 16px;
           border-radius:6px; margin:12px 0; }}
  .warn {{ background:#fff7ed; border-left:4px solid #ea580c; padding:12px 16px; border-radius:6px; }}
  .kpi {{ display:flex; flex-wrap:wrap; gap:14px; margin:14px 0; }}
  .kpi div {{ flex:1; min-width:150px; background:#f8fafc; border:1px solid var(--line);
              border-radius:8px; padding:12px 16px; }}
  .kpi b {{ display:block; font-size:22px; color:var(--blue); }}
  .kpi span {{ font-size:13px; color:var(--muted); }}
  code {{ background:#f1f5f9; padding:1px 5px; border-radius:4px; font-size:13px; }}
  footer {{ text-align:center; color:var(--muted); font-size:13px; padding:20px; }}
</style>
</head>
<body>
<header><div class="wrap">
  <h1>企业经营分析报告</h1>
  <p>2019—2024 年企业合成教学数据 · 基于已运行 Notebook 的真实结果</p>
</div></header>
<main>

<section>
  <h2>一、经营表现：营业收入与利润率分布</h2>
  <div class="kpi">
    <div><b>{rev['有效记录数']}</b><span>营业收入有效记录数</span></div>
    <div><b>{rev['均值']:,.2f}</b><span>营业收入均值（万元）</span></div>
    <div><b>{rev['中位数']:,.2f}</b><span>营业收入中位数（万元）</span></div>
    <div><b>{rev['最大值']:,.0f}</b><span>营业收入最大值（万元）</span></div>
  </div>
  <p>六年合并样本中，营业收入均值 {rev['均值']:,.2f} 万元明显大于中位数 {rev['中位数']:,.2f} 万元，
     最大值达 {rev['最大值']:,.0f} 万元而最小值为 0，样本标准差 {rev['样本标准差']:,.2f} 万元，
     表明收入呈<strong>明显右偏</strong>，少数企业收入极高，拉高了均值。</p>
  <p>利润率有效记录 {mar['有效记录数']} 条，均值 {ratio_pct(mar['均值'])}、中位数 {ratio_pct(mar['中位数'])} 两者接近，
     但标准差 {mar['样本标准差']:.4f}、最小值 {ratio_pct(mar['最小值'])}、最大值 {ratio_pct(mar['最大值'])}，
     说明多数企业利润率集中在均值附近，同时存在亏损与极高利润的极端值。</p>
</section>

<section>
  <h2>二、指标算法：行业利润率两种算法对比</h2>
  <p>选取差异最大的一组：<strong>{a['年度']} 年 {a['行业']}</strong>，共 {a['企业数']} 家企业（仅含利润率有效、行业已知的记录）。</p>
  <table>
    <tr><th>算法</th><th>数值</th><th>说明</th></tr>
    <tr><td>算术平均利润率</td><td>{ratio_pct(a['算术平均利润率'])}</td><td>各企业利润率的简单平均</td></tr>
    <tr><td>汇总比率利润率</td><td>{ratio_pct(a['汇总比率利润率'])}</td><td>净利润合计 ÷ 营业收入合计</td></tr>
    <tr><td>差额（算术 − 汇总）</td><td>{ratio_pct(a['差额'])}</td><td>汇总比率高出约 {abs(a['差额'])*100:.2f} 个百分点</td></tr>
    <tr><td>净利润合计（万元）</td><td>{a['净利润合计']:,.2f}</td><td>—</td></tr>
    <tr><td>营业收入合计（万元）</td><td>{a['营业收入合计']:,.2f}</td><td>—</td></tr>
  </table>
  <div class="note">汇总比率按营业收入加权。组内 E000157 的营业收入 77,960.75 万元、利润率 32.48%，
    收入与利润率均远高于多数企业，因此显著拉高汇总比率；算术平均给每家企业相同权重，结果更低。
    两种算法口径不同，不能互相替代。</div>
</section>

<section>
  <h2>三、样本范围：相邻年份平均营业收入对比</h2>
  <p>选取 <strong>{s['年份对']}</strong>，比较全样本与平衡样本（两年营业收入均有值的共同企业）两种口径。</p>
  <table>
    <tr><th>指标</th><th>全样本</th><th>平衡样本</th></tr>
    <tr><td>上年企业数</td><td>{s['全样本_上年企业数']}</td><td rowspan="2">{s['平衡样本_共同企业数']}（共同企业）</td></tr>
    <tr><td>本年企业数</td><td>{s['全样本_本年企业数']}</td></tr>
    <tr><td>上年平均营业收入（万元）</td><td>{s['全样本_上年均值']:,.2f}</td><td>{s['平衡样本_上年均值']:,.2f}</td></tr>
    <tr><td>本年平均营业收入（万元）</td><td>{s['全样本_本年均值']:,.2f}</td><td>{s['平衡样本_本年均值']:,.2f}</td></tr>
    <tr><td>均值差额（本年 − 上年，万元）</td><td>{s['全样本_均值差额']:,.2f}</td><td>{s['平衡样本_均值差额']:,.2f}</td></tr>
  </table>
  <div class="note">全样本口径下差额为 {s['全样本_均值差额']:,.2f} 万元，“略降”；平衡样本口径下为
    +{s['平衡样本_均值差额']:,.2f} 万元，“上升”，方向相反。平衡样本排除了本年新增或上年收入缺失的企业，
    说明样本范围改变会改变平均值的结论。</div>
</section>

<section>
  <h2>四、数据局限</h2>
  <div class="warn">
    <ul style="margin:0">
      <li>每年营业收入缺失 20—39 条、行业缺失 19—40 条；共有 11 份报告未匹配登记信息、58 条记录未匹配年度属性。</li>
      <li>单位不明、资产为负、员工数异常、会计恒等式异常的记录已按规则将相关值记缺失，但仍需回查原始报告与来源版本。</li>
      <li>缺失不等于零；现有资料不足以精确估计这些企业的真实收入与利润。</li>
      <li>组间统计差异与样本均值变化本身<strong>不能证明因果关系</strong>，结论仅适用于当前教学样本中的有效记录。</li>
    </ul>
  </div>
</section>

</main>
<footer>本报告由 AI 依据 Notebook 真实运行结果制作 · 金额单位为万元 · 比率以小数计算、页面按百分数展示</footer>
</body>
</html>
"""
path = OUT / "企业经营分析报告.html"
path.write_text(html, encoding="utf-8")
print("saved", path, f"({len(html)} chars)")
