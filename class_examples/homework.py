from loguru import logger
from cars import Car
from toyota_car import ToyotaCar


# def fibonacci(n: int):
#     if n <= 1:
#         return n
#     else:
#         return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    # example_result = fibonacci(n=3)
    # print(example_result)

    car_1 = Car(name="SUV")
    car_1.set_color("Black")
    car_1.print_info()

    car_2 = Car(name="Hachback")
    car_2.print_info()

    car_3 = ToyotaCar()
    car_3.set_color("Yellow")
    car_3.set_transmission(type = "Robot")
    car_3.print_info()

