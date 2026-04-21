class Car :
    def __init__(self,name,brand,price):
        self.name = name
        self.brand = brand
        self.price = price
    def __str__(self):
        return f"名字{self.name} 品牌{self.brand} 价格{self.price}"
    def __eq__(self, other):
        return self.name == other.name and self.brand == other.brand and self.price == other.price
car= Car( "suv","大众",50000)
print(car)
car1= Car( "suv","大众",50000)
print(car1==car)
