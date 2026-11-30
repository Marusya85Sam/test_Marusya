from abc import ABC

from homework_5.exceptions import LowFuelError, NotEnoughFuel


class Vehicle(ABC):
    def __init__(self, weight: int=0, fuel=0, fuel_consumption: float=0):
        self.weight = weight
        self.started=False
        self.fuel = fuel
        self.fuel_consumption = fuel_consumption

    def start(self):
        if not self.started:
            if self.fuel>0:
                self.started=True
            else:
                raise LowFuelError("Нет топлива, иди за канистрой")

    def move(self, distance: float):
        required_fuel = distance * self.fuel_consumption
        if self.fuel >= required_fuel:
            self.fuel-=required_fuel
        else:
            raise NotEnoughFuel("Бензина не хватает, до места не доедешь")
