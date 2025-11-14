"""
Python 基础：函数
"""

# ==================== 函数定义 ====================
print("===== 函数定义 =====")


def greet():
    """简单的问候函数"""
    print("你好，欢迎学习 Python！")


# 调用函数
greet()


# ==================== 带参数的函数 ====================
print("\n===== 带参数的函数 =====")


def greet_person(name):
    """带参数的问候函数"""
    print(f"你好，{name}！")


greet_person("张三")
greet_person("李四")


# ==================== 带默认参数的函数 ====================
print("\n===== 带默认参数的函数 =====")


def greet_with_title(name, title="先生"):
    """带默认参数的函数"""
    print(f"你好，{name}{title}！")


greet_with_title("张三")  # 使用默认值
greet_with_title("李四", "女士")  # 指定参数值


# ==================== 返回值 ====================
print("\n===== 返回值 =====")


def add(a, b):
    """返回两个数的和"""
    return a + b


result = add(5, 3)
print(f"5 + 3 = {result}")


# 返回多个值
def get_min_max(numbers):
    """返回列表的最小值和最大值"""
    return min(numbers), max(numbers)


nums = [3, 7, 2, 9, 4]
minimum, maximum = get_min_max(nums)
print(f"最小值: {minimum}, 最大值: {maximum}")


# ==================== 位置参数和关键字参数 ====================
print("\n===== 位置参数和关键字参数 =====")


def describe_person(name, age, city):
    """描述一个人的信息"""
    print(f"{name}，{age}岁，来自{city}")


# 位置参数
describe_person("张三", 25, "北京")

# 关键字参数
describe_person(name="李四", city="上海", age=30)

# 混合使用（位置参数必须在关键字参数之前）
describe_person("王五", age=28, city="广州")


# ==================== 可变参数 *args ====================
print("\n===== 可变参数 *args =====")


def sum_all(*numbers):
    """计算所有参数的和"""
    total = 0
    for num in numbers:
        total += num
    return total


print(f"sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
print(f"sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")


# ==================== 关键字可变参数 **kwargs ====================
print("\n===== 关键字可变参数 **kwargs =====")


def print_info(**info):
    """打印所有关键字参数"""
    for key, value in info.items():
        print(f"{key}: {value}")


print("个人信息:")
print_info(name="张三", age=25, city="北京", job="工程师")


# ==================== 综合使用 ====================
print("\n===== 综合使用 =====")


def complex_function(pos1, pos2, *args, kwarg1="default", **kwargs):
    """演示各种参数类型"""
    print(f"位置参数1: {pos1}")
    print(f"位置参数2: {pos2}")
    print(f"可变参数: {args}")
    print(f"关键字参数1: {kwarg1}")
    print(f"关键字可变参数: {kwargs}")


complex_function(1, 2, 3, 4, kwarg1="custom", extra1="value1", extra2="value2")


# ==================== 匿名函数 lambda ====================
print("\n===== 匿名函数 lambda =====")

# 基本语法：lambda 参数: 表达式
square = lambda x: x ** 2
print(f"square(5) = {square(5)}")

# 多个参数
multiply = lambda x, y: x * y
print(f"multiply(3, 4) = {multiply(3, 4)}")

# 在 sorted() 中使用
students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 92},
    {"name": "王五", "score": 78}
]
sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
print("按分数排序:")
for student in sorted_students:
    print(f"{student['name']}: {student['score']}")


# ==================== 递归函数 ====================
print("\n===== 递归函数 =====")


def factorial(n):
    """计算阶乘"""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


print(f"5! = {factorial(5)}")


# 斐波那契数列（递归版本）
def fibonacci(n):
    """返回第 n 个斐波那契数"""
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


print(f"第 10 个斐波那契数: {fibonacci(10)}")


# ==================== 函数文档字符串 ====================
print("\n===== 函数文档字符串 =====")


def calculate_area(length, width):
    """
    计算矩形面积

    参数:
        length (float): 长度
        width (float): 宽度

    返回:
        float: 矩形面积
    """
    return length * width


# 查看文档字符串
print(calculate_area.__doc__)


# ==================== 函数作为参数 ====================
print("\n===== 函数作为参数 =====")


def apply_operation(x, y, operation):
    """应用给定的操作函数"""
    return operation(x, y)


def add_nums(a, b):
    return a + b


def multiply_nums(a, b):
    return a * b


print(f"apply_operation(5, 3, add_nums) = {apply_operation(5, 3, add_nums)}")
print(f"apply_operation(5, 3, multiply_nums) = {apply_operation(5, 3, multiply_nums)}")


# ==================== 闭包 ====================
print("\n===== 闭包 =====")


def outer_function(x):
    """外部函数"""
    def inner_function(y):
        """内部函数，可以访问外部函数的变量"""
        return x + y
    return inner_function


add_5 = outer_function(5)
print(f"add_5(3) = {add_5(3)}")
print(f"add_5(10) = {add_5(10)}")


# ==================== 装饰器基础 ====================
print("\n===== 装饰器基础 =====")


def log_decorator(func):
    """装饰器：记录函数调用"""
    def wrapper(*args, **kwargs):
        print(f"调用函数: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"函数返回: {result}")
        return result
    return wrapper


@log_decorator
def multiply(a, b):
    return a * b


multiply(3, 4)


# ==================== 实战示例：判断素数 ====================
print("\n===== 实战示例：判断素数 =====")


def is_prime(n):
    """判断一个数是否为素数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


print(f"17 是素数: {is_prime(17)}")
print(f"18 是素数: {is_prime(18)}")


# ==================== 实战示例：温度转换 ====================
print("\n===== 实战示例：温度转换 =====")


def celsius_to_fahrenheit(celsius):
    """摄氏度转华氏度"""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """华氏度转摄氏度"""
    return (fahrenheit - 32) * 5/9


temp_c = 25
temp_f = celsius_to_fahrenheit(temp_c)
print(f"{temp_c}°C = {temp_f}°F")

temp_f = 77
temp_c = fahrenheit_to_celsius(temp_f)
print(f"{temp_f}°F = {temp_c}°C")
