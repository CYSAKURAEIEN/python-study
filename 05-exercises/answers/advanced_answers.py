"""
进阶练习题答案
"""

# ==================== 10. 类和对象 ====================
print("===== 10. 类和对象 =====")


# 10.1 Person 类
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"我叫{self.name}，今年{self.age}岁")


person = Person("张三", 25)
person.introduce()


# 10.2 银行账户类
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"存入 ¥{amount}，余额: ¥{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("余额不足")
        else:
            self.balance -= amount
            print(f"取出 ¥{amount}，余额: ¥{self.balance}")

    def get_balance(self):
        return self.balance


account = BankAccount("张三", 1000)
account.deposit(500)
account.withdraw(200)
print(f"当前余额: ¥{account.get_balance()}")


# 10.3 矩形类
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


rect = Rectangle(5, 10)
print(f"\n矩形面积: {rect.area()}")
print(f"矩形周长: {rect.perimeter()}")

# ==================== 11. 继承 ====================
print("\n===== 11. 继承 =====")


# 11.1 Animal、Dog、Cat
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} 发出声音")


class Dog(Animal):
    def speak(self):
        print(f"{self.name} 汪汪叫")


class Cat(Animal):
    def speak(self):
        print(f"{self.name} 喵喵叫")


dog = Dog("旺财")
cat = Cat("咪咪")
dog.speak()
cat.speak()


# 11.2 Shape、Circle、Rectangle
class Shape:
    def area(self):
        pass

    def perimeter(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14159 * self.radius


circle = Circle(5)
print(f"\n圆形面积: {circle.area():.2f}")
print(f"圆形周长: {circle.perimeter():.2f}")

# ==================== 14. 待办事项管理器 ====================
print("\n===== 14. 待办事项管理器 =====")


class TodoManager:
    def __init__(self):
        self.todos = []

    def add_task(self, task):
        self.todos.append({"task": task, "completed": False})
        print(f"已添加: {task}")

    def remove_task(self, index):
        if 0 <= index < len(self.todos):
            removed = self.todos.pop(index)
            print(f"已删除: {removed['task']}")
        else:
            print("无效的索引")

    def complete_task(self, index):
        if 0 <= index < len(self.todos):
            self.todos[index]["completed"] = True
            print(f"已完成: {self.todos[index]['task']}")
        else:
            print("无效的索引")

    def list_tasks(self):
        if not self.todos:
            print("没有任务")
            return
        print("\n待办事项:")
        for i, todo in enumerate(self.todos):
            status = "✓" if todo["completed"] else "○"
            print(f"{i}. [{status}] {todo['task']}")


# 使用示例
todo_mgr = TodoManager()
todo_mgr.add_task("学习 Python")
todo_mgr.add_task("做练习题")
todo_mgr.add_task("阅读文档")
todo_mgr.list_tasks()
todo_mgr.complete_task(0)
todo_mgr.list_tasks()

# ==================== 15. 简单计算器 ====================
print("\n===== 15. 简单计算器 =====")


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "错误：除数不能为零"
        return a / b


calc = Calculator()
print(f"10 + 5 = {calc.add(10, 5)}")
print(f"10 - 5 = {calc.subtract(10, 5)}")
print(f"10 * 5 = {calc.multiply(10, 5)}")
print(f"10 / 5 = {calc.divide(10, 5)}")

# ==================== 16. 学生成绩管理系统 ====================
print("\n===== 16. 学生成绩管理系统 =====")


class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def get_average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)


class GradeManager:
    def __init__(self):
        self.students = {}

    def add_student(self, name, student_id):
        self.students[student_id] = Student(name, student_id)
        print(f"已添加学生: {name}")

    def add_score(self, student_id, score):
        if student_id in self.students:
            self.students[student_id].add_score(score)
            print(f"已录入成绩: {score}")
        else:
            print("学生不存在")

    def get_top_student(self):
        if not self.students:
            return None
        return max(self.students.values(), key=lambda s: s.get_average())

    def list_all(self):
        print("\n所有学生:")
        for student in self.students.values():
            avg = student.get_average()
            print(f"{student.name} (ID: {student.student_id}): 平均分 {avg:.2f}")


# 使用示例
grade_mgr = GradeManager()
grade_mgr.add_student("张三", "001")
grade_mgr.add_student("李四", "002")
grade_mgr.add_score("001", 85)
grade_mgr.add_score("001", 92)
grade_mgr.add_score("002", 78)
grade_mgr.add_score("002", 88)
grade_mgr.list_all()

top = grade_mgr.get_top_student()
print(f"\n最高分学生: {top.name}, 平均分: {top.get_average():.2f}")

# ==================== 18. 猜数字游戏 ====================
print("\n===== 18. 猜数字游戏 =====")

import random


class GuessingGame:
    def __init__(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0

    def guess(self, number):
        self.attempts += 1
        if number < self.secret_number:
            return "太小了！"
        elif number > self.secret_number:
            return "太大了！"
        else:
            return f"恭喜！你猜对了！用了 {self.attempts} 次"

    def get_attempts(self):
        return self.attempts


# 模拟游戏
game = GuessingGame()
print(f"神秘数字: {game.secret_number}")  # 实际游戏中不显示
for guess_num in [50, 75, 60, 65, 63]:
    result = game.guess(guess_num)
    print(f"猜测 {guess_num}: {result}")
    if "恭喜" in result:
        break

# ==================== 19. 装饰器 ====================
print("\n===== 19. 装饰器 =====")

import time
from functools import wraps


# 19.1 计时装饰器
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} 执行时间: {end - start:.4f}秒")
        return result
    return wrapper


@timer
def slow_function():
    time.sleep(0.1)
    return "完成"


print(slow_function())


# 19.2 日志装饰器
def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"调用函数: {func.__name__}")
        print(f"参数: args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"返回值: {result}")
        return result
    return wrapper


@logger
def add(a, b):
    return a + b


result = add(3, 5)

# ==================== 20. 生成器 ====================
print("\n===== 20. 生成器 =====")


# 20.1 斐波那契生成器
def fibonacci_generator(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


print("\n前 10 个斐波那契数:")
for num in fibonacci_generator(10):
    print(num, end=" ")
print()


# 20.2 大文件读取生成器
def read_large_file(filename):
    """逐行读取大文件"""
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            yield line.strip()


# 使用示例（需要有实际文件）
# for line in read_large_file('large_file.txt'):
#     process(line)

print("\n生成器示例完成")
