# 第 57 天 · 把一页变成一段文字
from pptx import Presentation
p=Presentation("第6章 图.pptx")
u=0
while u<=201:
    jk=[]
    s=p.slides[u]
    for sh in s.shapes:
        if sh.has_text_frame:
            jk.append(sh.text_frame.text)
    for t in jk:
        print(repr(t))

    hk=[]
    for t in jk:
        if t.strip():
            hk.append(t)
    d=("\n".join(hk))
    dz={"页":u,"文字":d}
    print(t)
    u=u+1