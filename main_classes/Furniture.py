from main_classes.product import NoneElectrical

class Furniture(NoneElectrical):
    def __init__(self, name, price, weight, furniture_color):
        super().__init__(name, price, weight)
        self.furniture_color = furniture_color