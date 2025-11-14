"""
Python 基础：变量和数据类型
"""

# ==================== 变量定义 ====================
# Python 中不需要声明变量类型，直接赋值即可

# 整数 (int)
age = 25
print(f"年龄: {age}, 类型: {type(age)}")

# 浮点数 (float)
height = 1.75
print(f"身高: {height}m, 类型: {type(height)}")

# 字符串 (str)
name = "张三"
greeting = '你好'  # 单引号和双引号都可以
multiline = """这是
多行
字符串"""
print(f"姓名: {name}, 类型: {type(name)}")

# 布尔值 (bool)
is_student = True
is_graduated = False
print(f"是否为学生: {is_student}, 类型: {type(is_student)}")

# None 类型
nothing = None
print(f"空值: {nothing}, 类型: {type(nothing)}")

# ==================== 类型转换 ====================
print("\n===== 类型转换 =====")

# 字符串转整数
str_num = "100"
int_num = int(str_num)
print(f"'{str_num}' 转换为整数: {int_num}")

# 整数转字符串
num = 42
str_num = str(num)
print(f"{num} 转换为字符串: '{str_num}'")

# 字符串转浮点数
str_float = "3.14"
float_num = float(str_float)
print(f"'{str_float}' 转换为浮点数: {float_num}")

# 整数转布尔值 (0 为 False，非 0 为 True)
print(f"0 转布尔值: {bool(0)}")
print(f"1 转布尔值: {bool(1)}")
print(f"-5 转布尔值: {bool(-5)}")

# ==================== 变量命名规则 ====================
print("\n===== 变量命名规则 =====")

# 正确的命名方式
user_name = "李四"
_private_var = "私有变量"
userName = "驼峰命名法"
MAX_SIZE = 100  # 常量通常用全大写

# 错误的命名方式（注释掉，避免报错）
# 2nd_name = "错误"  # 不能以数字开头
# user-name = "错误"  # 不能包含连字符
# class = "错误"     # 不能使用 Python 保留字

print("变量命名要遵循规则：只能包含字母、数字、下划线，不能以数字开头")

# ==================== 多重赋值 ====================
print("\n===== 多重赋值 =====")

# 同时给多个变量赋值
x, y, z = 1, 2, 3
print(f"x={x}, y={y}, z={z}")

# 给多个变量赋相同的值
a = b = c = 0
print(f"a={a}, b={b}, c={c}")

# 交换变量值
m, n = 10, 20
print(f"交换前: m={m}, n={n}")
m, n = n, m
print(f"交换后: m={m}, n={n}")

# ==================== 常用内置函数 ====================
print("\n===== 常用内置函数 =====")

# type() - 查看类型
print(f"type(100) = {type(100)}")

# len() - 获取长度
text = "Hello Python"
print(f"'{text}' 的长度: {len(text)}")

# input() - 获取用户输入（示例代码，实际运行时会等待输入）
# user_input = input("请输入你的名字: ")
# print(f"你好, {user_input}!")

# id() - 获取对象的内存地址
num1 = 100
print(f"num1 的内存地址: {id(num1)}")
