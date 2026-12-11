import random

from faker import Faker

fake = Faker()


def generate_student(student_id: int) -> dict[str, int | str]:
    return {
        "ID": student_id,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": fake.random_int(min=18, max=80),
    }


def generate_students(count: int) -> list[dict[str, int | str]]:
    return [generate_student(student_id) for student_id in range(1, count + 1)]


if __name__ == "__main__":
    for student in generate_students(random.randint(1, 100)):
        print(student)