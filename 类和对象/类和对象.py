class Car :
    def __init__(self,name,brand,price):
        self.name = name
        self.brand = brand
        self.price = price
car= Car("suv","大众",50000)
print(car.__dict__)