from main_classes.Laptop import Laptop


class Lenovo(Laptop):
    def __init__(self, name, price, cpu, ram, voltage, serial):
        super().__init__(name, price, cpu, ram, voltage)
        self.serial = serial