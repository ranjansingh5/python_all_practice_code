#class creation
class Vehicle:
    color = "Black" #attributes
    petrolOrDiesel = "petrol"
    mileage = "10"

    def start(): #method
        print("When you press clutch and accelerator than vehicle is starting")


#object creation
car = Vehicle()
print(car.color)

bike = Vehicle()
print(bike.color)
print(bike.mileage)

