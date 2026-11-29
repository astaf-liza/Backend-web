
from dataclasses import dataclass
from datetime import datetime


masters = [
    {"id": 1, "name": "Анна", "specialization": "Парикмахер"},
    {"id": 2, "name": "Мария", "specialization": "Визажист"}
]

services = [
    {"id": 1, "title": "Женская стрижка", "price": 1500},
    {"id": 2, "title": "Укладка волос", "price": 1000}
]

appointments = []


@dataclass
class Appointment:
    id: int
    client_name: str
    master_id: int
    service_id: int
    time: str


def get_master(master_id):
    return next(
        (master for master in masters if master["id"] == master_id),
        None
    )


def get_service(service_id):
    return next(
        (service for service in services if service["id"] == service_id),
        None
    )


def is_working_time(time):
    try:
        appointment_time = datetime.strptime(time, "%H:%M").time()
    except (ValueError, TypeError):
        return False

    start_time = datetime.strptime("08:00", "%H:%M").time()
    end_time = datetime.strptime("20:00", "%H:%M").time()

    return start_time <= appointment_time <= end_time


def create_appointment(
    client_name: str,
    master_id: int,
    service_id: int,
    time: str
) -> Appointment | None:

    master = get_master(master_id)
    service = get_service(service_id)

    if not client_name or not master or not service:
        return None

    if not is_working_time(time):
        return None

    appointment = Appointment(
        id=len(appointments) + 1,
        client_name=client_name,
        master_id=master["id"],
        service_id=service["id"],
        time=time
    )

    appointments.append(appointment)

    return appointment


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
        "Сидорова А.А.", 1, 1, "00:00"
    )

    print("Количество записей после проверки времени:")
    print(len(appointments))

