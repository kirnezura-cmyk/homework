from cars import Car
from loguru import logger

class ToyotaCar(Car):
    def __init__(self):
        self.name = "RAV4"
        self.class_name = "Toyota"

        super().__init__(self.name)
        self.transmission = "Mechanical"

    def set_transmission(self, type: str):
        """
        Purpose: Set transmission
        :param type:
        :return:
        """
        self.transmission = type

    def print_info(self) -> None:
        """
        Purpose: Print info
        :return:
        """
        logger.info(f"\n"
                    f"Name: {self.class_name}-{self.name}\n"
                    f"Wheel_number: {self.wheel_number}\n"
                    f"Color: {self.color}\n"
                    f"Transmission: {self.transmission}")