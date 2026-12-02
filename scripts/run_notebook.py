"""用 jupyter_client 顺序执行 Notebook 并把实际输出写回文件。"""
import json
from pathlib import Path
from jupyter_client import KernelManager

NB = Path("第一题-企业经营分析.ipynb")
TIMEOUT = 300

nb = json.loads(NB.read_text(encoding="utf-8"))
km = KernelManager(kernel_name="python3")
km.start_kernel(cwd=str(NB.parent))
kc = km.client()
kc.start_channels()
kc.wait_for_ready(timeout=60)

try:
    for idx, cell in enumerate(nb["cells"]):
        if cell["cell_type"] != "code":
            continue
        code = "".join(cell["source"])
        if not code.strip():
            continue
        msg_id = kc.execute(code, store_history=True)
        outputs = []
        exec_count = None
        while True:
            msg = kc.get_iopub_msg(timeout=TIMEOUT)
            if msg["parent_header"].get("msg_id") != msg_id:
                continue
            mtype = msg["msg_type"]
            content = msg["content"]
            if mtype == "status" and content["execution_state"] == "idle":
                break
            if mtype == "execute_input":
                exec_count = content["execution_count"]
            elif mtype == "stream":
                outputs.append({"output_type": "stream", "name": content["name"], "text": content["text"]})
            elif mtype == "display_data":
                outputs.append({"output_type": "display_data", "data": content["data"], "metadata": content.get("metadata", {})})
            elif mtype == "execute_result":
                outputs.append({"output_type": "execute_result", "data": content["data"], "metadata": content.get("metadata", {}), "execution_count": content["execution_count"]})
            elif mtype == "error":
                outputs.append({"output_type": "error", "ename": content["ename"], "evalue": content["evalue"], "traceback": content["traceback"]})
        reply = kc.get_shell_msg(timeout=TIMEOUT)
        status = reply["content"]["status"]
        cell["execution_count"] = exec_count
        cell["outputs"] = outputs
        print(f"cell[{idx}] id={cell.get('id')} status={status} outputs={len(outputs)}")
        if status != "ok":
            print("  ERROR:", reply["content"].get("evalue", ""))
finally:
    kc.stop_channels()
    km.shutdown_kernel()

NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved", NB)
