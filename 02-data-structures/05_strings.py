"""
Python 数据结构：字符串 (String)
字符串是不可变的字符序列
"""

# ==================== 字符串创建 ====================
print("===== 字符串创建 =====")

# 单引号和双引号
str1 = 'Hello'
str2 = "World"
print(f"{str1} {str2}")

# 三引号（多行字符串）
multiline = """这是
多行
字符串"""
print(multiline)

# 转义字符
escaped = "他说：\"你好！\""
print(escaped)

# 原始字符串（忽略转义）
raw = r"C:\Users\name"
print(raw)

# ==================== 字符串访问 ====================
print("\n===== 字符串访问 =====")

text = "Python"

# 通过索引访问
print(f"第一个字符: {text[0]}")
print(f"最后一个字符: {text[-1]}")

# 字符串切片
print(f"text[1:4]: {text[1:4]}")
print(f"text[:3]: {text[:3]}")
print(f"text[3:]: {text[3:]}")
print(f"text[::2]: {text[::2]}")
print(f"text[::-1]: {text[::-1]}")  # 反转

# ==================== 字符串不可变性 ====================
print("\n===== 字符串不可变性 =====")

text = "Hello"
# text[0] = 'h'  # TypeError: 字符串不可变

# 只能创建新字符串
new_text = 'h' + text[1:]
print(f"新字符串: {new_text}")

# ==================== 字符串拼接 ====================
print("\n===== 字符串拼接 =====")

# + 运算符
str1 = "Hello"
str2 = "World"
result = str1 + " " + str2
print(f"+ 拼接: {result}")

# * 运算符（重复）
repeated = "Ha" * 3
print(f"* 重复: {repeated}")

# join() 方法（推荐用于多个字符串）
words = ["Python", "is", "awesome"]
sentence = " ".join(words)
print(f"join: {sentence}")

# ==================== 字符串格式化 ====================
print("\n===== 字符串格式化 =====")

name = "张三"
age = 25

# % 格式化（旧式）
text1 = "我叫 %s，今年 %d 岁" % (name, age)
print(text1)

# str.format()
text2 = "我叫 {}，今年 {} 岁".format(name, age)
print(text2)

# 带索引
text3 = "我叫 {0}，今年 {1} 岁，{0} 很高兴认识你".format(name, age)
print(text3)

# 带关键字
text4 = "我叫 {name}，今年 {age} 岁".format(name=name, age=age)
print(text4)

# f-string（Python 3.6+，推荐）
text5 = f"我叫 {name}，今年 {age} 岁"
print(text5)

# f-string 表达式
x = 10
y = 20
print(f"{x} + {y} = {x + y}")

# f-string 格式化
pi = 3.14159
print(f"π ≈ {pi:.2f}")  # 保留2位小数

number = 1234567
print(f"格式化数字: {number:,}")  # 千位分隔符

# ==================== 字符串方法 - 大小写 ====================
print("\n===== 字符串方法 - 大小写 =====")

text = "Hello World"

print(f"upper(): {text.upper()}")  # 全部大写
print(f"lower(): {text.lower()}")  # 全部小写
print(f"capitalize(): {text.capitalize()}")  # 首字母大写
print(f"title(): {text.title()}")  # 每个单词首字母大写
print(f"swapcase(): {text.swapcase()}")  # 大小写互换

# ==================== 字符串方法 - 查找和替换 ====================
print("\n===== 字符串方法 - 查找和替换 =====")

text = "hello world hello python"

# find() - 查找子串位置（找不到返回 -1）
print(f"find('world'): {text.find('world')}")
print(f"find('java'): {text.find('java')}")

# index() - 查找子串位置（找不到抛出异常）
print(f"index('python'): {text.index('python')}")

# count() - 统计子串出现次数
print(f"count('hello'): {text.count('hello')}")

# replace() - 替换子串
print(f"replace('hello', 'hi'): {text.replace('hello', 'hi')}")
print(f"replace('hello', 'hi', 1): {text.replace('hello', 'hi', 1)}")  # 只替换1次

# ==================== 字符串方法 - 判断 ====================
print("\n===== 字符串方法 - 判断 =====")

# 开头和结尾
print(f"'hello.py'.startswith('hello'): {'hello.py'.startswith('hello')}")
print(f"'hello.py'.endswith('.py'): {'hello.py'.endswith('.py')}")

# 内容类型
print(f"'123'.isdigit(): {'123'.isdigit()}")  # 是否全是数字
print(f"'abc'.isalpha(): {'abc'.isalpha()}")  # 是否全是字母
print(f"'abc123'.isalnum(): {'abc123'.isalnum()}")  # 是否全是字母或数字
print(f"'   '.isspace(): {'   '.isspace()}")  # 是否全是空白字符
print(f"'Hello World'.istitle(): {'Hello World'.istitle()}")  # 是否标题格式
print(f"'HELLO'.isupper(): {'HELLO'.isupper()}")  # 是否全大写
print(f"'hello'.islower(): {'hello'.islower()}")  # 是否全小写

# ==================== 字符串方法 - 分割和连接 ====================
print("\n===== 字符串方法 - 分割和连接 =====")

# split() - 分割字符串
text = "apple,banana,orange"
fruits = text.split(',')
print(f"split(','): {fruits}")

text2 = "one  two   three"
words = text2.split()  # 默认按空白字符分割
print(f"split(): {words}")

# splitlines() - 按行分割
multiline = "line1\nline2\nline3"
lines = multiline.splitlines()
print(f"splitlines(): {lines}")

# join() - 连接字符串
words = ["Python", "is", "great"]
sentence = " ".join(words)
print(f"' '.join(): {sentence}")

# partition() - 分成三部分
text = "hello-world"
parts = text.partition('-')
print(f"partition('-'): {parts}")

# ==================== 字符串方法 - 修剪 ====================
print("\n===== 字符串方法 - 修剪 =====")

text = "  hello world  "

print(f"strip(): '{text.strip()}'")  # 去除两端空白
print(f"lstrip(): '{text.lstrip()}'")  # 去除左端空白
print(f"rstrip(): '{text.rstrip()}'")  # 去除右端空白

# 去除指定字符
text2 = "***hello***"
print(f"strip('*'): '{text2.strip('*')}'")

# ==================== 字符串方法 - 对齐 ====================
print("\n===== 字符串方法 - 对齐 =====")

text = "Python"

print(f"center(20, '-'): '{text.center(20, '-')}'")  # 居中
print(f"ljust(20, '-'): '{text.ljust(20, '-')}'")  # 左对齐
print(f"rjust(20, '-'): '{text.rjust(20, '-')}'")  # 右对齐
print(f"zfill(10): '{text.zfill(10)}'")  # 左侧填充0

# ==================== 字符串编码 ====================
print("\n===== 字符串编码 =====")

text = "你好"

# 编码为字节
bytes_utf8 = text.encode('utf-8')
print(f"UTF-8 编码: {bytes_utf8}")

# 解码为字符串
decoded = bytes_utf8.decode('utf-8')
print(f"解码: {decoded}")

# ==================== 字符串遍历 ====================
print("\n===== 字符串遍历 =====")

text = "Python"

# 遍历字符
for char in text:
    print(char, end=" ")
print()

# 遍历索引和字符
for index, char in enumerate(text):
    print(f"{index}: {char}")

# ==================== 实战示例：验证邮箱 ====================
print("\n===== 实战示例：验证邮箱 =====")


def is_valid_email(email):
    """简单的邮箱验证"""
    if '@' not in email:
        return False
    if email.count('@') != 1:
        return False
    if not email.endswith('.com') and not email.endswith('.cn'):
        return False
    return True


emails = ["user@example.com", "invalid.email", "test@test.cn"]
for email in emails:
    print(f"{email}: {is_valid_email(email)}")

# ==================== 实战示例：提取文件名和扩展名 ====================
print("\n===== 实战示例：提取文件名和扩展名 =====")

filepath = "documents/report.pdf"

# 方法1：使用字符串方法
filename = filepath.split('/')[-1]
name, ext = filename.rsplit('.', 1)
print(f"文件名: {name}, 扩展名: {ext}")

# 方法2：使用 os.path
import os
name2 = os.path.basename(filepath)
name3, ext2 = os.path.splitext(filepath)
print(f"basename: {name2}")
print(f"splitext: 名称={name3}, 扩展名={ext2}")

# ==================== 实战示例：格式化表格 ====================
print("\n===== 实战示例：格式化表格 =====")

students = [
    ("张三", 85, "A"),
    ("李四", 92, "A"),
    ("王五", 78, "B")
]

print("姓名      分数  等级")
print("-" * 20)
for name, score, grade in students:
    print(f"{name:6s} {score:4d}  {grade:2s}")

# ==================== 实战示例：密码强度检查 ====================
print("\n===== 实战示例：密码强度检查 =====")


def check_password_strength(password):
    """检查密码强度"""
    if len(password) < 8:
        return "弱：密码太短"

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)

    strength = sum([has_upper, has_lower, has_digit, has_special])

    if strength == 4:
        return "强"
    elif strength >= 2:
        return "中"
    else:
        return "弱"


passwords = ["abc", "Password123", "MyP@ssw0rd!", "12345678"]
for pwd in passwords:
    print(f"{pwd:15s} -> {check_password_strength(pwd)}")

# ==================== 实战示例：文本统计 ====================
print("\n===== 实战示例：文本统计 =====")

text = "Python is a great programming language. Python is easy to learn."

words = text.lower().replace('.', '').split()
word_count = len(words)
char_count = len(text)
sentence_count = text.count('.') + text.count('!') + text.count('?')

print(f"字符数: {char_count}")
print(f"单词数: {word_count}")
print(f"句子数: {sentence_count}")

# ==================== 实战示例：URL 解析 ====================
print("\n===== 实战示例：URL 解析 =====")

url = "https://www.example.com/path/page.html?name=value&key=data"

# 提取协议
protocol = url.split('://')[0]
print(f"协议: {protocol}")

# 提取域名
domain = url.split('://')[1].split('/')[0]
print(f"域名: {domain}")

# 提取路径
path = '/' + '/'.join(url.split('://')[1].split('/')[1:]).split('?')[0]
print(f"路径: {path}")

# 提取查询参数
if '?' in url:
    query = url.split('?')[1]
    print(f"查询参数: {query}")
