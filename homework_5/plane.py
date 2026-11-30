from homework_5.base import Vehicle
from homework_5.exceptions import CargoOverload


class Plane(Vehicle):
    cargo: int = 0
    max_cargo: int = 0

    def __init__(self, weight=0, fuel: float = 0, fuel_consumption: float=0, max_cargo: int = 0):
        super().__init__(weight, fuel, fuel_consumption)
        self.max_cargo = max_cargo

    def load_cargo(self, amount: int):
        if self.cargo+amount <= self.max_cargo:
            self.cargo += amount
        else:
            raise CargoOverload("Много груза")

    def remove_all_cargo(self):
        previous_cargo = self.cargo
        self.cargo = 0
        return previous_cargo
    