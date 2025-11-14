"""
Python 面向对象编程：继承
"""

# ==================== 基本继承 ====================
print("===== 基本继承 =====")


# 父类（基类）
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} 发出声音")


# 子类（派生类）
class Dog(Animal):
    def speak(self):
        print(f"{self.name} 汪汪叫")


class Cat(Animal):
    def speak(self):
        print(f"{self.name} 喵喵叫")


# 使用
dog = Dog("旺财")
cat = Cat("咪咪")

dog.speak()
cat.speak()

# ==================== super() 函数 ====================
print("\n===== super() 函数 =====")


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"我叫{self.name}，{self.age}岁")


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # 调用父类的 __init__
        self.student_id = student_id

    def introduce(self):
        super().introduce()  # 调用父类的 introduce
        print(f"学号: {self.student_id}")


student = Student("张三", 20, "001")
student.introduce()

# ==================== 多继承 ====================
print("\n===== 多继承 =====")


class Flyable:
    def fly(self):
        print("飞行中...")


class Swimmable:
    def swim(self):
        print("游泳中...")


class Duck(Animal, Flyable, Swimmable):
    def speak(self):
        print(f"{self.name} 嘎嘎叫")


duck = Duck("唐老鸭")
duck.speak()
duck.fly()
duck.swim()

# ==================== 方法解析顺序 (MRO) ====================
print("\n===== 方法解析顺序 (MRO) =====")

print(f"Duck 的 MRO: {Duck.__mro__}")
print(f"Duck 的 MRO 列表: {Duck.mro()}")

# ==================== 重写和扩展 ====================
print("\n===== 重写和扩展 =====")


class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print("启动车辆")

    def stop(self):
        print("停止车辆")


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def start(self):
        # 完全重写
        print(f"{self.brand} {self.model} 启动引擎")

    def honk(self):
        # 新增方法
        print("按喇叭：嘀嘀！")


class ElectricCar(Car):
    def start(self):
        # 扩展父类方法
        super().start()
        print("电池检查完成")


car = Car("丰田", "卡罗拉")
car.start()
car.honk()

e_car = ElectricCar("特斯拉", "Model 3")
e_car.start()

# ==================== 抽象基类 ====================
print("\n===== 抽象基类 =====")

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        """计算面积"""
        pass

    @abstractmethod
    def perimeter(self):
        """计算周长"""
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14159 * self.radius


# 不能实例化抽象类
# shape = Shape()  # TypeError

rect = Rectangle(5, 10)
print(f"矩形面积: {rect.area()}")
print(f"矩形周长: {rect.perimeter()}")

circle = Circle(5)
print(f"圆形面积: {circle.area():.2f}")
print(f"圆形周长: {circle.perimeter():.2f}")

# ==================== isinstance 和 issubclass ====================
print("\n===== isinstance 和 issubclass =====")

dog = Dog("旺财")
cat = Cat("咪咪")

print(f"dog 是 Dog 的实例: {isinstance(dog, Dog)}")
print(f"dog 是 Animal 的实例: {isinstance(dog, Animal)}")
print(f"dog 是 Cat 的实例: {isinstance(dog, Cat)}")

print(f"Dog 是 Animal 的子类: {issubclass(Dog, Animal)}")
print(f"Dog 是 Cat 的子类: {issubclass(Dog, Cat)}")

# ==================== 实战示例：员工管理系统 ====================
print("\n===== 实战示例：员工管理系统 =====")


class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    def get_info(self):
        return f"员工: {self.name}, ID: {self.emp_id}"


class Manager(Employee):
    def __init__(self, name, emp_id, department):
        super().__init__(name, emp_id)
        self.department = department
        self.subordinates = []

    def add_subordinate(self, employee):
        self.subordinates.append(employee)

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, 部门: {self.department}, 下属: {len(self.subordinates)}人"


class Developer(Employee):
    def __init__(self, name, emp_id, language):
        super().__init__(name, emp_id)
        self.language = language

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, 语言: {self.language}"


# 创建员工
manager = Manager("张经理", "M001", "技术部")
dev1 = Developer("李开发", "D001", "Python")
dev2 = Developer("王开发", "D002", "Java")

manager.add_subordinate(dev1)
manager.add_subordinate(dev2)

print(manager.get_info())
print(dev1.get_info())
print(dev2.get_info())
