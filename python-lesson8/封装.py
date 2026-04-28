class Car:
    def __init__(self, brand, model, color, owner):
        self.brand = brand  # 品牌
        self.model = model  # 型号
        self.color = color  # 颜色
        self.__owner = owner  # 拥有者（私有属性）

    def start(self):  # 启动
        print(f'{self.brand} {self.model} 正在启动...')

    def run(self):  # 行驶
        print(f'{self.brand} {self.model} 正在行驶...')

    def stop(self):  # 停止
        print(f'{self.brand} {self.model} 停止行驶...')

    # 提供获取/修改私有属性的方法
    def get_owner(self):
        return self.__owner
 
    def set_owner(self, new_owner):
        self.__owner = new_owner


if __name__ == '__main__':
    # 实例化时补全所有参数
    car = Car(brand='Audi', model='A6', color='黑色', owner='张三')

    print(car.brand)  # 输出: Audi
    print(car.model)  # 输出: A6
    print(car.color)  # 输出: 黑色
    print(car.get_owner())  # 输出: 张三

    # 调用方法
    car.start()
    car.run()
    car.stop()