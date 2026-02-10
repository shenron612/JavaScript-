class Car:
    def __init__(self, make, model, price):
        self.make = make
        self.model = model
        self.price = price
    def price_with_tax(self, tax_percentage):
        return self.price+(tax_percentage*self.price)
Car1 = Car('Toyota', 'Camry', 3500000)
print(Car1.price_with_tax(0.3))
Car2 = Car('Ford', 'Mustang', 5500000)
Car3 = Car('Honda', 'Civic', 2500000)
