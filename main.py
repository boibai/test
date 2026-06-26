from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class MessageInput(BaseModel):
    name: str
    message: str


@app.get("/")
def read_root():
    return {"message": "FastAPI sample is running"}


@app.post("/echo")
def echo(data: MessageInput):
    return {
        "name": data.name,
        "message": data.message,
        "reply": f"{data.name}님이 보낸 메시지: {data.message}",
    }
