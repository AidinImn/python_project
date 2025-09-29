from main_classes.product import Electrical

class Mobile(Electrical):
    def __init__(self, name, brand, price, screen_size, voltage, mobile_no):
        super().__init__(name, price, voltage, mobile_no)
        self.screen_size = screen_size
        self.brand = brand