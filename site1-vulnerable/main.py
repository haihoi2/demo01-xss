from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Comment(BaseModel):
    user: str
    text: str

db = [{"user": "Admin", "text": "Chào mừng tới hệ thống ETON SOP!"}]

@app.get("/comments")
def get_comments():
    return db

@app.post("/comments")
def add_comment(comment: Comment):
    # LỖI: Không kiểm tra hay lọc dữ liệu đầu vào
    db.append(comment.dict())
    return {"status": "Đã lưu"}