

from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import Column, Integer, String, Float, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import uvicorn


app = FastAPI()


# Существующие категории услуг
categories = [
    {"id": 1, "name": "Стрижки и укладки"},
    {"id": 2, "name": "Маникюр и педикюр"},
    {"id": 3, "name": "Брови и ресницы"},
    {"id": 4, "name": "Спа-процедуры"}
]


# Модель для проверки входящих данных
class ServiceCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    categoryId: int
    title: str = Field(min_length=1, max_length=100)
    desc: str = Field(min_length=1, max_length=100)
    duration: int = Field(ge=30, le=180)
    price: float = Field(gt=0)


# Подключение к существующей базе данных
DATABASE_PATH = Path(__file__).parent.parent / "Task-3" / "salon.db"

engine = create_engine(
    f"sqlite:///{DATABASE_PATH.as_posix()}",
    connect_args={"check_same_thread": False}
)

Base = declarative_base()


# Модель услуги для SQLite
class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    categoryId = Column(Integer, nullable=False)
    title = Column(String(100), nullable=False)
    desc = Column(String(100), nullable=False)
    duration = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)


# Создание таблицы услуг
Base.metadata.create_all(bind=engine)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Создание новой услуги
@app.post("/services", status_code=201)
def create_service(service_data: ServiceCreate):
    # Проверяем существование категории
    category_exists = any(
        category["id"] == service_data.categoryId
        for category in categories
    )

    if not category_exists:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    session = SessionLocal()

    try:
        new_service = Service(
            categoryId=service_data.categoryId,
            title=service_data.title,
            desc=service_data.desc,
            duration=service_data.duration,
            price=service_data.price
        )

        session.add(new_service)
        session.commit()
        session.refresh(new_service)

        return {
            "id": new_service.id,
            "categoryId": new_service.categoryId,
            "title": new_service.title,
            "desc": new_service.desc,
            "duration": new_service.duration,
            "price": new_service.price
        }

    finally:
        session.close()


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
