
from dataclasses import dataclass


# Данные мастеров
masters = [
    {"id": 1, "name": "Анна", "specialization": "Парикмахер"},
    {"id": 2, "name": "Мария", "specialization": "Визажист"}
]

# Данные услуг
services = [
    {"id": 1, "title": "Женская стрижка", "price": 1500},
    {"id": 2, "title": "Укладка волос", "price": 1000}
]

# Список записей клиентов
appointments = []


# Класс записи клиента
@dataclass
class Appointment:
    id: int
    client_name: str
    master_id: int
    service_id: int
    time: str


# Поиск мастера по идентификатору
def get_master(master_id):
    for master in masters:
        if master["id"] == master_id:
            return master
    return None


# Поиск услуги по идентификатору
def get_service(service_id):
    for service in services:
        if service["id"] == service_id:
            return service
    return None


# Создание записи клиента
def create_appointment(
    client_name: str,
    master_id: int,
    service_id: int,
    time: str
) -> Appointment | None:

    master = get_master(master_id)
    service = get_service(service_id)

    # Проверяем заполнение всех полей
    if not client_name or not time or master is None or service is None:
        return None

    new_appointment = Appointment(
        id=len(appointments) + 1,
        client_name=client_name,
        master_id=master["id"],
        service_id=service["id"],
        time=time
    )

    appointments.append(new_appointment)

    return new_appointment


# Проверка работы программы
if __name__ == "__main__":

    first_appointment = create_appointment(
        "Иванова А.А.", 1, 1, "10:00"
    )

    second_appointment = create_appointment(
        "Петрова А.А.", 1, 1, "11:00"
    )

    print("Список записей:")

    for appointment in appointments:
        print(appointment.client_name, appointment.time)

    no_correct_appointment = create_appointment(
        "", 1, 1, "12:00"
    )

    print("Количество записей после некорректного запроса:")
    print(len(appointments))

