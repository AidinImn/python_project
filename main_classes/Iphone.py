from main_classes.product import mobile

class Iphone(mobile):
    def __init__(self, name, size, price, voltage, serial, mobile_no):
        super().__init__(name, size, price, voltage, mobile_no)
        self.serial = serial