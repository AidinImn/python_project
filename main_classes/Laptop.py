from main_classes.product import Electrical

class Laptop(Electrical):
    def __init__(self, name, brand, price, ram, cpu, voltage):
        super().__init__(name, brand, price, voltage)
        self.ram = ram
        self.cpu = cpu