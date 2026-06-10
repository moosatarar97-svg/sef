class BMW:
    def fuel_type(self):
        print("BMW uses Petrol or Diesel fuel")
    
    def max_speed(self):
        print("BMW max speed is 250 km/h")


class Ferrari:
    def fuel_type(self):
        print("Ferrari uses Premium Petrol fuel")
    
    def max_speed(self):
        print("Ferrari max speed is 320 km/h")


# Polymorphism in action
for car in (BMW(), Ferrari()):
    car.fuel_type()
    car.max_speed()
    print()