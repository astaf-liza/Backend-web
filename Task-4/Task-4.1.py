

from pydantic import BaseModel, Field


# Модель создания услуги
class ServiceCreate(BaseModel):
    categoryId: int = Field(
        ...,
        description="Идентификатор категории"
    )

    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Название услуги"
    )

    desc: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Описание услуги"
    )

    duration: int = Field(
        ...,
        ge=30,
        le=180,
        description="Продолжительность услуги в минутах"
    )

    price: float = Field(
        ...,
        gt=0,
        description="Стоимость услуги"
    )


# Проверка работы модели
if __name__ == "__main__":
    service = ServiceCreate(
        categoryId=1,
        title="Женская стрижка",
        desc="Стрижка волос с укладкой",
        duration=60,
        price=1500
    )

    print("Данные услуги:")
    print(service.model_dump())
