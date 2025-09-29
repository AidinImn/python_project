from main_classes.product import Mobile

class Samsung(Mobile):
    def __init__(self, name, brand, price, voltage, serie, mobile_no):
        super().__init__(name, brand, price, voltage, mobile_no)
        self.serie = serie