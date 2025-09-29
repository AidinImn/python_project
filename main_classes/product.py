from main_classes.product import product

class product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __reper__(self):
        return f"{self.__dict__}"