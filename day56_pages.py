# 第 57 天 · 把一页变成一段文字
from pptx import Presentation
import json
p=Presentation("第6章 图.pptx")
all_pages=[]
u=0
while u<=201:
    jk=[]
    s=p.slides[u]
    for sh in s.shapes:
        if sh.has_text_frame:
            jk.append(sh.text_frame.text)
    hk=[]
    for t in jk:
        if t.strip():
            hk.append(t)
    d=("\n".join(hk))
    all_pages.append({"页":u+1,"文字":d})
    u=u+1
print(f"共{len(all_pages)}页")
print(all_pages[20])
with open("chunks.json","w",encoding="utf-8") as f:
    json.dump(all_pages,f,ensure_ascii=False,indent=2)
    print("存好了")