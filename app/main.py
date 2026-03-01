from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import os

from . import models
from . import feedback_store

static_dir = os.path.join(os.path.dirname(__file__), "..", "static")

my_awesome_application = FastAPI(
    title="Контрольная работа №1",
    description="Пример решения контрольной работы по FastAPI",
    version="1.0.0"
)

@my_awesome_application.get("/", response_class=FileResponse)
async def read_root():
    """
    Возвращает HTML-страницу index.html из папки static.
    """
    index_path = os.path.join(static_dir, "index.html")
    if not os.path.exists(index_path):
        raise HTTPException(status_code=404, detail="HTML file not found")
    return FileResponse(index_path)


@my_awesome_application.post("/calculate")
async def calculate_sum(num1: float, num2: float):
    """
    Принимает два числа и возвращает их сумму.
    """
    result = num1 + num2
    return {"result": result}


sample_user = models.User(name="Артур Дворецкий", id=1)

@my_awesome_application.get("/users", response_model=models.User)
async def get_user():
    """
    Возвращает данные тестового пользователя.
    """
    return sample_user


@my_awesome_application.post("/user")
async def check_if_adult(user: models.UserAge):
    """
    Принимает JSON с именем и возрастом, возвращает те же данные
    с флагом is_adult.
    """
    user_data = user.model_dump()
    user_data["is_adult"] = user.age >= 18
    return user_data


@my_awesome_application.post("/feedback", response_model=dict)
async def create_feedback(feedback: models.Feedback):
    """
    Принимает JSON с отзывом, валидирует его (в т.ч. на запрещенные слова)
    и сохраняет в списке. Возвращает подтверждение.
    """
    feedback_store.feedbacks.append(feedback.model_dump())
    print(f"Сохраненные отзывы: {feedback_store.feedbacks}") # Для демонстрации

    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}


# ---- Блок для запуска приложения напрямую (опционально) ----
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run("app.main:my_awesome_application", host="127.0.0.1", port=8000, reload=True)
