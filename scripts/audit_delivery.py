"""核对第7节交付要求：代码位置、输出、HTML、README、Git 排除。"""
import json
import subprocess
from pathlib import Path

nb = json.loads(Path("第一题-企业经营分析.ipynb").read_text(encoding="utf-8"))
code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
with_output = [c for c in code_cells if c.get("outputs")]
print(f"代码单元格 {len(code_cells)} 个，含实际输出 {len(with_output)} 个")
print("全部有执行计数:", all(c.get("execution_count") is not None for c in code_cells))
print("无报错输出:", all(not any(o["output_type"] == "error" for o in c.get("outputs", [])) for c in code_cells))

html = Path("outputs/企业经营分析报告.html").read_text(encoding="utf-8")
print(f"\nHTML: {len(html)} 字节, DOCTYPE={html.startswith('<!DOCTYPE html>')}, section数={html.count('<section>')}, 表格数={html.count('<table>')}")

readme = Path("README.md").read_text(encoding="utf-8")
print(f"\nREADME 含复跑方法: {'复跑方法' in readme}")

tracked = subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout
print(f"Git 跟踪 {len(tracked.splitlines())} 文件")
print("data/ 被跟踪:", any(x.startswith("data/") for x in tracked.splitlines()))
print("课件被跟踪:", any("经济金融机器学习" in x for x in tracked.splitlines()))
