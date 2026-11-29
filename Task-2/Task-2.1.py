

from fastapi import FastAPI
import uvicorn


app = FastAPI()


# Список категорий услуг
categories = [
    {
        "id": 1,
        "name": "Стрижки и укладки",
        "servicesCount": 5
    },
    {
        "id": 2,
        "name": "Маникюр и педикюр",
        "servicesCount": 5
    },
    {
        "id": 3,
        "name": "Брови и ресницы",
        "servicesCount": 4
    },
    {
        "id": 4,
        "name": "Спа-процедуры",
        "servicesCount": 4
    }
]


# Получение списка всех категорий
@app.get("/categories")
def get_categories():
    return categories


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
