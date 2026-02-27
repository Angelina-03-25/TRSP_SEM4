from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from models import User, UserWithAge, Feedback
import uvicorn

app = FastAPI()

feedbacks = []
@app.get("/")
def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

@app.get("/html", response_class=HTMLResponse)
async def get_html():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/calculate")
async def calculate(num1: int, num2: int):
    return {"result": num1 + num2}

@app.get("/users")
async def get_user():
    user = User(name="Павел Горячев", id=1)
    return user.model_dump()

@app.post("/user")
async def check_adult(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }
@app.post("/feedback")
async def submit_feedback(feedback_data: Feedback):
    feedbacks.append(feedback_data)
    return {"message": f"Спасибо, {feedback_data.name}! Ваш отзыв сохранён."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)