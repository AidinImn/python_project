from main_classes.product import Product

class NoneElectrical(Product):
    def __init__(self, name, price, weight):
        super().__init__(name, price)
        self.weight = weight