from homework_5.base import Vehicle
from homework_5.car import Car
from homework_5.engine import Engine
from homework_5.exceptions import CargoOverload, LowFuelError, NotEnoughFuel
from homework_5.plane import Plane


def test_homework():
    # 1. Проверяем базовый транспорт и запуск без топлива
    v = Vehicle(weight=1000, fuel=0, fuel_consumption=10)
    try:
        v.start()
        assert False, "Ошибка: должен был сработать LowFuelError"
    except LowFuelError:
        print("1. LowFuelError сработал верно!")

    # 2. Проверяем заправку, запуск и поездку
    v.fuel = 50
    v.start()
    assert v.started is True
    v.move(4)  # потратит 4 * 10 = 40 литров, останется 10
    assert v.fuel == 10
    print("2. Запуск и поездка работают верно!")

    # 3. Проверяем нехватку топлива на дистанцию
    try:
        v.move(2)  # нужно 20 литров, а есть только 10
        assert False, "Ошибка: должен был сработать NotEnoughFuel"
    except NotEnoughFuel:
        print("3. NotEnoughFuel сработал верно!")

    # 4. Проверяем машину и установку двигателя
    car = Car(weight=1500, fuel=60, fuel_consumption=8)
    engine = Engine(volume=2.0, pistons=4)
    car.set_engine(engine)
    assert car.engine.volume == 2.0
    assert car.engine.pistons == 4
    print("4. Car и Engine работают верно!")

    # 5. Проверяем самолет, погрузку, перегруз и разгрузку
    plane = Plane(weight=5000, fuel=500, fuel_consumption=50, max_cargo=1000)
    plane.load_cargo(600)
    assert plane.cargo == 600

    try:
        plane.load_cargo(500)  # 600 + 500 = 1100 > 1000
        assert False, "Ошибка: должен был сработать CargoOverload"
    except CargoOverload:
        assert plane.cargo == 600  # груз не должен был измениться
        print("5. CargoOverload сработал верно!")

    unloaded = plane.remove_all_cargo()
    assert unloaded == 600
    assert plane.cargo == 0
    print("6. Разгрузка самолета работает верно!")

    print("\nВСЕ ПРОВЕРКИ ПРОЙДЕНЫ УСПЕШНО!")


if __name__ == "__main__":
    test_homework()