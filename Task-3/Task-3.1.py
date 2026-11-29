
from pathlib import Path

from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Путь к базе данных
DATABASE_PATH = Path(__file__).parent / "salon.db"

engine = create_engine(
    f"sqlite:///{DATABASE_PATH.as_posix()}",
    echo=False
)

Base = declarative_base()


# Модель мастера
class Master(Base):
    __tablename__ = "masters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)


# Создание таблиц базы данных
Base.metadata.create_all(bind=engine)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Добавление начальных данных
def add_initial_masters():
    session = SessionLocal()

    try:
        if session.query(Master).count() == 0:
            masters = [
                Master(name="Анна", specialization="Парикмахер"),
                Master(name="Мария", specialization="Визажист")
            ]

            session.add_all(masters)
            session.commit()

        print("Список мастеров:")

        for master in session.query(Master).all():
            print(
                f"ID: {master.id}, "
                f"Имя: {master.name}, "
                f"Специализация: {master.specialization}"
            )

    finally:
        session.close()


if __name__ == "__main__":
    add_initial_masters()
