# 第 57 天 · 从 202 页里挑出最该看的 3 页
import requests, json
from config import API_KEY

def get_vec(ts):
    out = []
    for i in range(0, len(ts), 64):        # 一次最多送 64 条，所以要排队送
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

print("正在把 202 页变成数字，等几秒...")
V = get_vec(ts)

q = "什么是图"
Q = get_vec([q])[0]

sc = []
for i in range(len(V)):
    sc.append((dot(Q, V[i]), i))
sc.sort(reverse=True)

print(f"问题：{q}")
for s, i in sc[:3]:
    print(round(s, 3), f"第{d[i]['页']}页", d[i]["文字"][:40].replace("\n", " "))
