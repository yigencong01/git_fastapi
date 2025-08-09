from fastapi import FastAPI
from datetime import datetime
from math import pi


app = FastAPI()

@app.get("/hlwdyz")
def hello_world():
    return {"message": "Hello, World!YangZhou"}

@app.get("/date")
# 获取今天的日期
def get_date():
    today = datetime.now().date()
    return {"date": today.isoformat()}

@app.post("/circle_s")
# 获取圆的面积
def get_circle_s(radius: float = 5):
    area = round(pi * radius ** 2, 2)
    return {"area": area}

