class BMW:
    def __init__(self, fuel_type, max_speed):
        self.fuel_type = fuel_type
        self.max_speed = max_speed

    def __str__(self):
        return f"BMW - Fuel: {self.fuel_type}, Max Speed: {self.max_speed}"

class Ferrari:
    def __init__(self, fuel_type, max_speed):
        self.fuel_type = fuel_type
        self.max_speed = max_speed

    def __str__(self):
        return f"Ferrari - Fuel: {self.fuel_type}, Max Speed: {self.max_speed}"

car1 = BMW("Petrol", "400 kph")
car2 = Ferrari("Electricity", "350 kph")

for car in (car1, car2):
    print(car)
