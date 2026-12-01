from typing import Any
from loguru import logger

LOCAL_DATABASE = dict()

# Код должен быть читабельный
# Методы должны быть понятны для пользователя
# Код должен быть поддерживаемый

# def add_student(name:str, age:int, height:int, weight:int) -> dict[Any, Any] | None:
#     """
#     :return:
#     """
#     print("=========\nadd student\n=========")
#
#     name   = input("enter student name: ")
#     age    = int(input("enter student age: "))
#     height = int(input("enter student height: "))
#     weight = int(input("enter student weight: "))
#
#     student = {
#         "name": name,
#         "age": age,
#         "height": height,
#         "weight": weight
#     }
#
#     LOCAL_DATABASE.update({name: student})
#
# def init_local_database_test(count: int=3) -> None:
#     add_student(name="Alex", age=19, height=168, weight=71)
#     add_student(name="Sasha", age=19, height=168, weight=71)
#     add_student(name="Pasha", age=19, height=168, weight=71)
#
    # val = 0
    # while val < count:
    #     add_student()
    #     val += 1
    #


def init_local_database() -> None:
    """
    Description: Наполнить базу данный информацией о трех студентах
    :return: None
    """

    student_1 = {
        "name": "Alex",
        "age": 19,
        "height": 170,
        "weight": 68
    }

    student_2 = {
        "name": "Sasha",
        "age": 18,
        "height": 168,
        "weight": 71
    }

    student_3 = {
        "name": "Pasha",
        "age": 18,
        "height": 178,
        "weight": 75
    }

    list_of_student = [
        ("id1",student_1),
        ("id2",student_2),
        ("id3",student_3) ]

    for student in list_of_student:
        LOCAL_DATABASE.update({student[0]:student[1]})

def search_by_id(student_id:str) -> dict[Any, Any] | None:
    """
    Description: Search student by student id
    student_id: ID str
    :return: Dict with student data
    """
    logger.info("=========\nsearch student\n=========")

    if student_id not in LOCAL_DATABASE:
        logger.error("такого ученика нет")
        return None
    else:
        return LOCAL_DATABASE[student_id]

def search_student_by_name(student_name:str) -> dict[Any, Any] | None:
    """
    Description: Search student by student name
    student_name: name
    :return: Dict with student data
    """
    for id, data in LOCAL_DATABASE.items():
        if data.get("name") == student_name:
            return data
    return None


if __name__ == '__main__':
    init_local_database()
    logger.info(f"{LOCAL_DATABASE}")
    search_student = "Alex"

    # student = search_by_id(student_id=search_student)
    student = search_student_by_name(student_name=search_student)
    logger.info(f"Студент найден: {student}")

    # Test example
    # init_local_database_test()
    # logger.info(f"{LOCAL_DATABASE}")