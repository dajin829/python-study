# 第 60 天 · 让 RAG 第一次开口
import requests, json
from config import API_KEY

def get_vec(ts):
    out = []
    for i in range(0, len(ts), 64):
        r = requests.post(
            "https://open.bigmodel.cn/api/paas/v4/embeddings",
            headers={"Authorization": "Bearer " + API_KEY},
            json={"model": "embedding-3", "input": ts[i:i + 64]},
            timeout=120,
        )
        out = out + [x["embedding"] for x in r.json()["data"]]
    return out

def dot(a, b):
    s = 0
    for x, y in zip(a, b):
        s = s + x * y
    return s

d = json.load(open("chunks.json", encoding="utf-8"))
ts = [x["文字"] if x["文字"].strip() else "(空白页)" for x in d]

print("正在算 202 页的数字...")
V = get_vec(ts)


while True:
    q = input("请输入你的问题：")
    if q.strip() == "":
        print("你没输入\n")
        continue
    else:
        print("正在算问题的数字...")
    Q = get_vec([q])[0]
    sc = []
    for i in range(len(V)):
        if len(d[i]["文字"])>=30:
            sc.append((dot(Q, V[i]), i))
    sc.sort(reverse=True)

    zh = ""
    for s, i in sc[:5]:
        print("挑中", f"第{d[i]['页']}页", d[i]["文字"].replace("\n", " "))
        zh = zh +f"【第{d[i]['页']}页】" + d[i]["文字"] + "\n"

    r = requests.post(
        "https://open.bigmodel.cn/api/paas/v4/chat/completions",
        headers={"Authorization": "Bearer " + API_KEY},
        json={"model": "glm-4-plus", "messages": [{"role": "user", "content":
          "只根据下面的资料回答，资料里没有就说不知道。每句话末尾必须标注它来自哪个页码标签，比如【第111页】。不能确定的句子不要写。\n\n资料：\n" + zh + "\n\n问题：" + q}]},
        timeout=90,
    )
    print("----- 模型回答 -----")
    a=r.json()["choices"][0]["message"]["content"]
    print(a)
    again=input("是否继续提问？(q退出，回车继续)")
    if again == "q":
        break


 