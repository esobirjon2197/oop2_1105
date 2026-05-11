
# 2-m
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        print(f"{self.brand} {self.model} motori ishga tushdi")


class Bike:
    def ride(self):
        print("Velosiped haydalmoqda")


class Driver:
    def drive(self, vehicle):
        if hasattr(vehicle, "start_engine"):
            vehicle.start_engine()
        else:
            print("Bu transport vositasini haydab bo‘lmaydi")


car = Car("Chevrolet", "Cobalt")
bike = Bike()

driver = Driver()


driver.drive(car)
driver.drive(bike)
