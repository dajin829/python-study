# 第 57 天 · 给每句话算一个"指纹"
import requests
from config import API_KEY

def get_vec(ts):
    # 一次把三句话送进去，拿回三个指纹（每个是 2048 个小数）
    r = requests.post(
        "https://open.bigmodel.cn/api/paas/v4/embeddings",
        headers={"Authorization": "Bearer " + API_KEY},
        json={"model": "embedding-3", "input": ts},
        timeout=30,
    )
    return [x["embedding"] for x in r.json()["data"]]

def dot(a, b):
    # 两个指纹越像，这个数越接近 1；没关系就接近 0
    s = 0
    for x, y in zip(a, b):
        s = s + x * y
    return s

w = ["今天很热", "天气温度很高", "我昨天吃了拉面"]
v = get_vec(w)

for t, x in zip(w, v):
    print(round(dot(v[0], x), 4), t)
