from homework_5.base import Vehicle
from homework_5.engine import Engine

class Car(Vehicle):
    engine: Engine = None

    def set_engine(self, engine: Engine):
        self.engine = engine
