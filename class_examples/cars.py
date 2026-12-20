from loguru import logger

class Car:
    """
    Purpose: Class for car class
    """
    __DEFAULT_WHEELS = 4

    def __init__(self, name: str):
        self.name = name
        self.wheel_number = self.__DEFAULT_WHEELS
        self.color = "White"

    def print_info(self) -> None:
        """
        Purpose: Print info
        :return:
        """
        logger.info(f"\n"
                    f"Name: {self.name}\n"
                    f"Wheel_number: {self.wheel_number}\n"
                    f"Color: {self.color}")

    def set_color(self, given_color: str):
        self.color = given_color
