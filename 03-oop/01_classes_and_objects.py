"""
Python 面向对象编程：类和对象
"""

# ==================== 定义类 ====================
print("===== 定义类 =====")


# 定义一个简单的类
class Person:
    """人类"""
    pass


# 创建对象（实例化）
p1 = Person()
p2 = Person()

print(f"p1: {p1}")
print(f"p2: {p2}")
print(f"p1 和 p2 是不同的对象: {p1 is not p2}")

# ==================== 类属性和实例属性 ====================
print("\n===== 类属性和实例属性 =====")


class Dog:
    # 类属性（所有实例共享）
    species = "犬科动物"

    def __init__(self, name, age):
        # 实例属性（每个实例独有）
        self.name = name
        self.age = age


# 创建实例
dog1 = Dog("旺财", 3)
dog2 = Dog("大黄", 5)

# 访问实例属性
print(f"dog1: {dog1.name}, {dog1.age}岁")
print(f"dog2: {dog2.name}, {dog2.age}岁")

# 访问类属性
print(f"dog1.species: {dog1.species}")
print(f"Dog.species: {Dog.species}")

# 修改类属性
Dog.species = "Canine"
print(f"修改后 dog1.species: {dog1.species}")

# ==================== __init__ 构造方法 ====================
print("\n===== __init__ 构造方法 =====")


class Student:
    def __init__(self, name, age, grade):
        """初始化方法"""
        print(f"创建学生对象: {name}")
        self.name = name
        self.age = age
        self.grade = grade


student = Student("张三", 20, "A")
print(f"学生: {student.name}, {student.age}岁, 成绩{student.grade}")

# ==================== 实例方法 ====================
print("\n===== 实例方法 =====")


class Calculator:
    def __init__(self):
        self.result = 0

    def add(self, value):
        """加法"""
        self.result += value
        return self

    def subtract(self, value):
        """减法"""
        self.result -= value
        return self

    def get_result(self):
        """获取结果"""
        return self.result


calc = Calculator()
result = calc.add(10).add(5).subtract(3).get_result()
print(f"计算结果: {result}")

# ==================== 类方法 ====================
print("\n===== 类方法 =====")


class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        """从字符串创建日期对象（类方法）"""
        year, month, day = map(int, date_string.split('-'))
        return cls(year, month, day)

    def __str__(self):
        return f"{self.year}-{self.month:02d}-{self.day:02d}"


# 普通方式创建
date1 = Date(2024, 1, 1)
print(f"date1: {date1}")

# 使用类方法创建
date2 = Date.from_string("2024-12-25")
print(f"date2: {date2}")

# ==================== 静态方法 ====================
print("\n===== 静态方法 =====")


class MathUtils:
    @staticmethod
    def is_even(number):
        """判断是否为偶数"""
        return number % 2 == 0

    @staticmethod
    def factorial(n):
        """计算阶乘"""
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result


# 调用静态方法
print(f"10 是偶数: {MathUtils.is_even(10)}")
print(f"5! = {MathUtils.factorial(5)}")

# ==================== 属性装饰器 @property ====================
print("\n===== 属性装饰器 @property =====")


class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        """获取半径"""
        return self._radius

    @radius.setter
    def radius(self, value):
        """设置半径"""
        if value < 0:
            raise ValueError("半径不能为负数")
        self._radius = value

    @property
    def area(self):
        """计算面积"""
        return 3.14159 * self._radius ** 2

    @property
    def circumference(self):
        """计算周长"""
        return 2 * 3.14159 * self._radius


circle = Circle(5)
print(f"半径: {circle.radius}")
print(f"面积: {circle.area:.2f}")
print(f"周长: {circle.circumference:.2f}")

# 修改半径
circle.radius = 10
print(f"新半径: {circle.radius}")
print(f"新面积: {circle.area:.2f}")

# ==================== 私有属性和方法 ====================
print("\n===== 私有属性和方法 =====")


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # 私有属性

    def deposit(self, amount):
        """存款"""
        if amount > 0:
            self.__balance += amount
            print(f"存入 {amount} 元")

    def withdraw(self, amount):
        """取款"""
        if amount > self.__balance:
            print("余额不足")
        else:
            self.__balance -= amount
            print(f"取出 {amount} 元")

    def get_balance(self):
        """获取余额"""
        return self.__balance

    def __display_info(self):
        """私有方法"""
        print(f"账户信息：{self.owner}, 余额: {self.__balance}")


account = BankAccount("张三", 1000)
account.deposit(500)
account.withdraw(200)
print(f"余额: {account.get_balance()}")

# 不能直接访问私有属性
# print(account.__balance)  # AttributeError

# 实际上可以通过名称改编访问（不推荐）
print(f"通过改编名称访问: {account._BankAccount__balance}")

# ==================== __str__ 和 __repr__ ====================
print("\n===== __str__ 和 __repr__ =====")


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        """用户友好的字符串表示"""
        return f"《{self.title}》- {self.author}"

    def __repr__(self):
        """开发者友好的字符串表示"""
        return f"Book('{self.title}', '{self.author}', {self.year})"


book = Book("Python编程", "张三", 2024)
print(f"str(book): {str(book)}")
print(f"repr(book): {repr(book)}")
print(f"直接打印: {book}")

# ==================== 运算符重载 ====================
print("\n===== 运算符重载 =====")


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """重载 + 运算符"""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """重载 - 运算符"""
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        """重载 * 运算符（标量乘法）"""
        return Vector(self.x * scalar, self.y * scalar)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(2, 3)
v2 = Vector(4, 5)

v3 = v1 + v2
print(f"v1 + v2 = {v3}")

v4 = v2 - v1
print(f"v2 - v1 = {v4}")

v5 = v1 * 3
print(f"v1 * 3 = {v5}")

# ==================== 比较运算符重载 ====================
print("\n===== 比较运算符重载 =====")


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        """重载 == 运算符"""
        return self.age == other.age

    def __lt__(self, other):
        """重载 < 运算符"""
        return self.age < other.age

    def __str__(self):
        return f"{self.name}({self.age}岁)"


p1 = Person("张三", 25)
p2 = Person("李四", 30)
p3 = Person("王五", 25)

print(f"{p1} == {p3}: {p1 == p3}")
print(f"{p1} < {p2}: {p1 < p2}")
print(f"{p2} > {p1}: {p2 > p1}")

# ==================== 容器方法 ====================
print("\n===== 容器方法 =====")


class MyList:
    def __init__(self):
        self.items = []

    def add(self, item):
        """添加元素"""
        self.items.append(item)

    def __len__(self):
        """重载 len()"""
        return len(self.items)

    def __getitem__(self, index):
        """重载 [] 读取"""
        return self.items[index]

    def __setitem__(self, index, value):
        """重载 [] 赋值"""
        self.items[index] = value

    def __contains__(self, item):
        """重载 in 运算符"""
        return item in self.items

    def __iter__(self):
        """支持迭代"""
        return iter(self.items)


my_list = MyList()
my_list.add(1)
my_list.add(2)
my_list.add(3)

print(f"长度: {len(my_list)}")
print(f"第一个元素: {my_list[0]}")
print(f"2 in my_list: {2 in my_list}")

print("遍历:")
for item in my_list:
    print(item, end=" ")
print()

# ==================== 实战示例：学生管理系统 ====================
print("\n===== 实战示例：学生管理系统 =====")


class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.scores = {}

    def add_score(self, subject, score):
        """添加成绩"""
        self.scores[subject] = score

    def get_average(self):
        """计算平均分"""
        if not self.scores:
            return 0
        return sum(self.scores.values()) / len(self.scores)

    def __str__(self):
        avg = self.get_average()
        return f"学号: {self.student_id}, 姓名: {self.name}, 平均分: {avg:.2f}"


class StudentManager:
    def __init__(self):
        self.students = {}

    def add_student(self, student):
        """添加学生"""
        self.students[student.student_id] = student

    def get_student(self, student_id):
        """获取学生"""
        return self.students.get(student_id)

    def list_all(self):
        """列出所有学生"""
        for student in self.students.values():
            print(student)


# 使用示例
manager = StudentManager()

s1 = Student("001", "张三", 20)
s1.add_score("语文", 85)
s1.add_score("数学", 92)
s1.add_score("英语", 78)

s2 = Student("002", "李四", 22)
s2.add_score("语文", 90)
s2.add_score("数学", 88)
s2.add_score("英语", 95)

manager.add_student(s1)
manager.add_student(s2)

print("所有学生:")
manager.list_all()
