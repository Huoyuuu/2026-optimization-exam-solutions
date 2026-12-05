# 从 book/parts/*.typ 里把每道真题的解答（#exam-q 到下一个 #exam-q 或标题之前）摘出来，按年份重排，写成 book/years-body.typ。
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
parts = sorted((root / "book/parts").glob("[0-9]*.typ"))
lib = (root / "book/lib.typ").read_text(encoding="utf-8")
ids = re.findall(r'"(\d{4}-\d{4}[AB]?)"', lib.split("#let exam-ids")[1].split(")")[0])

cn = "一二三四五六七八九十"
def key(no):
    m = re.match(r"([一二三四五六七八九十]+|\d+)(.*)", no)
    h = m.group(1)
    n = int(h) if h.isdigit() else (10 + (cn.index(h[1]) + 1 if len(h) > 1 else 0) if h.startswith("十") else cn.index(h[0]) + 1)
    return (n, m.group(2))

blocks = {}
for p in parts:
    lines = p.read_text(encoding="utf-8").split("\n")
    cur = None
    for ln in lines:
        m = re.match(r'#exam-q\("([^"]+)",\s*"([^"]+)"', ln)
        if m:
            cur = (m.group(1), m.group(2))
            blocks[cur] = [re.sub(r",\s*lbl:\s*<[^>]*>", "", ln)]
        elif cur and (ln.startswith("=") or ln.startswith("#pred") or ln.startswith("#exam-q")):
            cur = None
        elif cur:
            blocks[cur].append(ln.replace('#include "gen/', '#include "parts/gen/'))

out = ['#import "/book/lib.typ": *', ""]
for p in parts:  # 各专题文件顶部定义的辅助函数
    t = p.read_text(encoding="utf-8")
    for m in re.finditer(r"^#let .*?\n}\n", t, re.M | re.S):
        out.append(m.group(0))
for i in ids:
    qs = sorted([k for k in blocks if k[0] == i], key=lambda k: key(k[1]))
    if not qs:
        continue
    out.append(f"= #exam-name(\"{i}\")")
    out.append("")
    for k in qs:
        out += blocks[k]
        out.append("")
(root / "book/years-body.typ").write_text("\n".join(out), encoding="utf-8", newline="\n")
print(len(blocks), "blocks")
