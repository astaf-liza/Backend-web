

from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import uvicorn


app = FastAPI()


# Подключение к существующей базе данных
DATABASE_PATH = Path(__file__).parent / "salon.db"

engine = create_engine(
    f"sqlite:///{DATABASE_PATH.as_posix()}",
    connect_args={"check_same_thread": False}
)

Base = declarative_base()


# Модель мастера
class Master(Base):
    __tablename__ = "masters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)


Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Получение списка мастеров
@app.get("/masters")
def get_masters(specialization: Optional[str] = None):
    session = SessionLocal()

    try:
        query = session.query(Master)

        if specialization:
            query = query.filter(
                Master.specialization == specialization
            )

        masters = query.all()

        return [
            {
                "id": master.id,
                "name": master.name,
                "specialization": master.specialization
            }
            for master in masters
        ]

    finally:
        session.close()


# Получение одного мастера по ID
@app.get("/masters/{master_id}")
def get_master(master_id: int):
    session = SessionLocal()

    try:
        master = session.query(Master).filter(
            Master.id == master_id
        ).first()

        if master is None:
            raise HTTPException(
                status_code=404,
                detail="Master not found"
            )

        return {
            "id": master.id,
            "name": master.name,
            "specialization": master.specialization
        }

    finally:
        session.close()


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
