class Vehicle:
    def __init__(self,name, max_speed, mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage

car=Vehicle(
    input("Enter car name: "),
    int(input("Enter top speed: ")),
    int(input("Enter mileage: "))
)

print(f"Car name is: {car.name} \nTop speed is: {car.max_speed} \nMileage is: {car.mileage}")

