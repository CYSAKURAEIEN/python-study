"""
Python 文件操作：JSON 和 CSV 处理
"""

import json
import csv
import os

# ==================== JSON 基础 ====================
print("===== JSON 基础 =====")

# Python 对象
person = {
    "name": "张三",
    "age": 25,
    "city": "北京",
    "hobbies": ["reading", "coding", "gaming"],
    "married": False
}

# 写入 JSON 文件
with open('person.json', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=2)
print("JSON 文件已写入")

# 读取 JSON 文件
with open('person.json', 'r', encoding='utf-8') as f:
    loaded_person = json.load(f)
    print(f"从文件读取: {loaded_person}")

# Python 对象转 JSON 字符串
json_str = json.dumps(person, ensure_ascii=False, indent=2)
print(f"\nJSON 字符串:\n{json_str}")

# JSON 字符串转 Python 对象
parsed = json.loads(json_str)
print(f"解析 JSON: {parsed}")

# ==================== JSON 数组 ====================
print("\n===== JSON 数组 =====")

students = [
    {"id": "001", "name": "张三", "score": 85},
    {"id": "002", "name": "李四", "score": 92},
    {"id": "003", "name": "王五", "score": 78}
]

# 写入 JSON 数组
with open('students.json', 'w', encoding='utf-8') as f:
    json.dump(students, f, ensure_ascii=False, indent=2)

# 读取 JSON 数组
with open('students.json', 'r', encoding='utf-8') as f:
    loaded_students = json.load(f)
    print("学生列表:")
    for student in loaded_students:
        print(f"  {student['name']}: {student['score']}")

# ==================== CSV 写入 ====================
print("\n===== CSV 写入 =====")

# 写入基本 CSV
with open('data.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    # 写入表头
    writer.writerow(['姓名', '年龄', '城市'])
    # 写入数据行
    writer.writerow(['张三', 25, '北京'])
    writer.writerow(['李四', 30, '上海'])
    writer.writerow(['王五', 28, '广州'])
print("CSV 文件已写入")

# 写入字典列表
data = [
    {'name': '张三', 'age': 25, 'city': '北京'},
    {'name': '李四', 'age': 30, 'city': '上海'},
    {'name': '王五', 'age': 28, 'city': '广州'}
]

with open('data_dict.csv', 'w', newline='', encoding='utf-8') as f:
    fieldnames = ['name', 'age', 'city']
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)
print("字典 CSV 文件已写入")

# ==================== CSV 读取 ====================
print("\n===== CSV 读取 =====")

# 读取基本 CSV
with open('data.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    print("CSV 内容:")
    for row in reader:
        print(row)

# 读取为字典
with open('data_dict.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    print("\nCSV 字典内容:")
    for row in reader:
        print(f"{row['name']}, {row['age']}岁, {row['city']}")

# ==================== 实战示例：JSON 配置文件 ====================
print("\n===== 实战示例：JSON 配置文件 =====")


class ConfigManager:
    def __init__(self, config_file):
        self.config_file = config_file
        self.config = {}

    def load(self):
        """加载配置"""
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
            print("配置已加载")
        except FileNotFoundError:
            print("配置文件不存在，使用默认配置")
            self.config = self.get_default_config()

    def save(self):
        """保存配置"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
        print("配置已保存")

    def get(self, key, default=None):
        """获取配置项"""
        return self.config.get(key, default)

    def set(self, key, value):
        """设置配置项"""
        self.config[key] = value

    def get_default_config(self):
        """默认配置"""
        return {
            "host": "localhost",
            "port": 8080,
            "debug": False
        }


config = ConfigManager('config.json')
config.load()
config.set('port', 3000)
config.set('debug', True)
config.save()

# ==================== 实战示例：CSV 数据分析 ====================
print("\n===== 实战示例：CSV 数据分析 =====")

# 创建示例数据
sales_data = [
    {'product': 'Apple', 'quantity': 100, 'price': 5.0},
    {'product': 'Banana', 'quantity': 150, 'price': 3.0},
    {'product': 'Orange', 'quantity': 80, 'price': 4.0},
    {'product': 'Apple', 'quantity': 50, 'price': 5.0},
]

with open('sales.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['product', 'quantity', 'price'])
    writer.writeheader()
    writer.writerows(sales_data)


def analyze_sales(filename):
    """分析销售数据"""
    product_totals = {}

    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            product = row['product']
            quantity = int(row['quantity'])
            price = float(row['price'])
            total = quantity * price

            if product in product_totals:
                product_totals[product] += total
            else:
                product_totals[product] = total

    print("销售统计:")
    for product, total in product_totals.items():
        print(f"{product}: ¥{total:.2f}")


analyze_sales('sales.csv')

# ==================== 实战示例：JSON 转 CSV ====================
print("\n===== 实战示例：JSON 转 CSV =====")


def json_to_csv(json_file, csv_file):
    """JSON 转 CSV"""
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if not data:
        print("JSON 文件为空")
        return

    fieldnames = data[0].keys()

    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"已转换: {json_file} -> {csv_file}")


json_to_csv('students.json', 'students.csv')

# ==================== 实战示例：CSV 转 JSON ====================
print("\n===== 实战示例：CSV 转 JSON =====")


def csv_to_json(csv_file, json_file):
    """CSV 转 JSON"""
    data = []

    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)

    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"已转换: {csv_file} -> {json_file}")


csv_to_json('students.csv', 'students_from_csv.json')

# 清理测试文件
for file in ['person.json', 'students.json', 'data.csv', 'data_dict.csv',
             'config.json', 'sales.csv', 'students.csv', 'students_from_csv.json']:
    if os.path.exists(file):
        os.remove(file)
print("\n测试文件已清理")
