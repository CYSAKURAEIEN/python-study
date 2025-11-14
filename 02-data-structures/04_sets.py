"""
Python 数据结构：集合 (Set)
集合是无序且不重复的元素集
"""

# ==================== 集合创建 ====================
print("===== 集合创建 =====")

# 使用花括号
fruits = {"苹果", "香蕉", "橙子"}
print(f"水果集合: {fruits}")

# 使用 set() 构造函数
numbers = set([1, 2, 3, 4, 5])
print(f"数字集合: {numbers}")

# 从字符串创建
chars = set("hello")
print(f"字符集合: {chars}")

# 空集合（必须使用 set()）
empty_set = set()
print(f"空集合: {empty_set}")

# 注意：{} 创建的是空字典，不是空集合
empty_dict = {}
print(f"空字典类型: {type(empty_dict)}")

# ==================== 集合特性 ====================
print("\n===== 集合特性 =====")

# 自动去重
numbers = {1, 2, 2, 3, 3, 3, 4, 4, 5}
print(f"自动去重: {numbers}")

# 无序（每次输出顺序可能不同）
print(f"集合是无序的: {numbers}")

# 不能包含可变对象（列表、字典等）
# invalid_set = {[1, 2], [3, 4]}  # TypeError
valid_set = {(1, 2), (3, 4)}  # 元组是可以的
print(f"包含元组的集合: {valid_set}")

# ==================== 集合添加元素 ====================
print("\n===== 集合添加元素 =====")

fruits = {"苹果", "香蕉"}
print(f"原集合: {fruits}")

# add() - 添加单个元素
fruits.add("橙子")
print(f"add 后: {fruits}")

# 添加已存在的元素（无效果）
fruits.add("苹果")
print(f"添加已存在元素: {fruits}")

# update() - 添加多个元素
fruits.update(["葡萄", "西瓜"])
print(f"update 后: {fruits}")

# 也可以用多个参数
fruits.update(["芒果"], ["樱桃"])
print(f"多参数 update: {fruits}")

# ==================== 集合删除元素 ====================
print("\n===== 集合删除元素 =====")

numbers = {1, 2, 3, 4, 5}

# remove() - 删除指定元素（不存在会报错）
numbers.remove(3)
print(f"remove(3) 后: {numbers}")

# discard() - 删除指定元素（不存在不报错）
numbers.discard(4)
print(f"discard(4) 后: {numbers}")

numbers.discard(10)  # 不存在，不报错
print(f"discard(10) 后: {numbers}")

# pop() - 随机删除一个元素
popped = numbers.pop()
print(f"pop() 返回: {popped}, 集合: {numbers}")

# clear() - 清空集合
numbers_copy = {1, 2, 3}
numbers_copy.clear()
print(f"clear 后: {numbers_copy}")

# ==================== 集合运算 ====================
print("\n===== 集合运算 =====")

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

# 并集 (union 或 |)
union1 = set_a.union(set_b)
union2 = set_a | set_b
print(f"并集: {union1}")
print(f"并集 |: {union2}")

# 交集 (intersection 或 &)
intersection1 = set_a.intersection(set_b)
intersection2 = set_a & set_b
print(f"交集: {intersection1}")
print(f"交集 &: {intersection2}")

# 差集 (difference 或 -)
difference1 = set_a.difference(set_b)
difference2 = set_a - set_b
print(f"差集 A-B: {difference1}")
print(f"差集 B-A: {set_b - set_a}")

# 对称差集 (symmetric_difference 或 ^)
sym_diff1 = set_a.symmetric_difference(set_b)
sym_diff2 = set_a ^ set_b
print(f"对称差集: {sym_diff1}")
print(f"对称差集 ^: {sym_diff2}")

# ==================== 集合关系判断 ====================
print("\n===== 集合关系判断 =====")

set_a = {1, 2, 3}
set_b = {1, 2, 3, 4, 5}
set_c = {1, 2, 3}
set_d = {4, 5, 6}

# 子集 (issubset 或 <=)
print(f"A 是 B 的子集: {set_a.issubset(set_b)}")
print(f"A <= B: {set_a <= set_b}")

# 真子集 (<)
print(f"A < B: {set_a < set_b}")
print(f"A < C: {set_a < set_c}")  # 相等，不是真子集

# 超集 (issuperset 或 >=)
print(f"B 是 A 的超集: {set_b.issuperset(set_a)}")
print(f"B >= A: {set_b >= set_a}")

# 真超集 (>)
print(f"B > A: {set_b > set_a}")

# 不相交 (isdisjoint)
print(f"A 和 D 不相交: {set_a.isdisjoint(set_d)}")
print(f"A 和 B 不相交: {set_a.isdisjoint(set_b)}")

# ==================== 集合查询 ====================
print("\n===== 集合查询 =====")

fruits = {"苹果", "香蕉", "橙子"}

# in - 成员检测
print(f"'苹果' in fruits: {'苹果' in fruits}")
print(f"'葡萄' in fruits: {'葡萄' in fruits}")

# len() - 获取元素数量
print(f"集合大小: {len(fruits)}")

# ==================== 遍历集合 ====================
print("\n===== 遍历集合 =====")

numbers = {1, 2, 3, 4, 5}

for num in numbers:
    print(num, end=" ")
print()

# ==================== 集合推导式 ====================
print("\n===== 集合推导式 =====")

# 基本语法
squares = {x**2 for x in range(1, 6)}
print(f"平方数集合: {squares}")

# 带条件
even_squares = {x**2 for x in range(1, 11) if x % 2 == 0}
print(f"偶数的平方: {even_squares}")

# ==================== 冻结集合 (frozenset) ====================
print("\n===== 冻结集合 (frozenset) =====")

# frozenset 是不可变的集合
frozen = frozenset([1, 2, 3, 4, 5])
print(f"冻结集合: {frozen}")

# 不能修改
# frozen.add(6)  # AttributeError

# 可以作为字典的键或集合的元素
dict_with_set_key = {frozen: "value"}
print(f"以集合为键的字典: {dict_with_set_key}")

set_of_sets = {frozenset([1, 2]), frozenset([3, 4])}
print(f"集合的集合: {set_of_sets}")

# ==================== 实战示例：去重 ====================
print("\n===== 实战示例：去重 =====")

numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
print(f"原列表: {numbers}")
print(f"去重后: {unique_numbers}")

# 保持顺序的去重
def unique_with_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

unique_ordered = unique_with_order(numbers)
print(f"保持顺序去重: {unique_ordered}")

# ==================== 实战示例：查找共同好友 ====================
print("\n===== 实战示例：查找共同好友 =====")

zhang_friends = {"李四", "王五", "赵六", "钱七"}
li_friends = {"张三", "王五", "钱七", "孙八"}

# 共同好友（交集）
common = zhang_friends & li_friends
print(f"共同好友: {common}")

# 所有好友（并集）
all_friends = zhang_friends | li_friends
print(f"所有好友: {all_friends}")

# 只是张三的好友（差集）
only_zhang = zhang_friends - li_friends
print(f"只是张三的好友: {only_zhang}")

# ==================== 实战示例：标签系统 ====================
print("\n===== 实战示例：标签系统 =====")

articles = [
    {"title": "文章1", "tags": {"Python", "编程", "教程"}},
    {"title": "文章2", "tags": {"Java", "编程", "设计模式"}},
    {"title": "文章3", "tags": {"Python", "数据分析", "机器学习"}},
]

# 查找包含特定标签的文章
search_tags = {"Python"}
matching_articles = [
    article for article in articles
    if search_tags.issubset(article["tags"])
]

print(f"包含 {search_tags} 标签的文章:")
for article in matching_articles:
    print(f"  {article['title']}: {article['tags']}")

# 所有标签
all_tags = set()
for article in articles:
    all_tags.update(article["tags"])
print(f"所有标签: {all_tags}")

# ==================== 实战示例：权限检查 ====================
print("\n===== 实战示例：权限检查 =====")

# 用户权限
user_permissions = {"read", "write", "delete"}

# 需要的权限
required_permissions = {"read", "write"}

# 检查是否有足够权限
has_permission = required_permissions.issubset(user_permissions)
print(f"用户权限: {user_permissions}")
print(f"需要权限: {required_permissions}")
print(f"是否有权限: {has_permission}")

# 缺少的权限
missing_permissions = required_permissions - user_permissions
if missing_permissions:
    print(f"缺少权限: {missing_permissions}")
else:
    print("权限充足")

# ==================== 实战示例：词汇分析 ====================
print("\n===== 实战示例：词汇分析 =====")

text1 = "Python is a great programming language"
text2 = "Java is also a great programming language"

words1 = set(text1.lower().split())
words2 = set(text2.lower().split())

# 共同词汇
common_words = words1 & words2
print(f"共同词汇: {common_words}")

# 独特词汇
unique_to_text1 = words1 - words2
print(f"文本1独有: {unique_to_text1}")

unique_to_text2 = words2 - words1
print(f"文本2独有: {unique_to_text2}")

# ==================== 实战示例：数据验证 ====================
print("\n===== 实战示例：数据验证 =====")

# 有效的颜色
valid_colors = {"red", "green", "blue", "yellow", "black", "white"}

# 用户输入
user_colors = ["red", "purple", "green", "orange"]

# 验证
for color in user_colors:
    if color in valid_colors:
        print(f"✓ {color} 是有效颜色")
    else:
        print(f"✗ {color} 不是有效颜色")

# 无效颜色
invalid_colors = set(user_colors) - valid_colors
if invalid_colors:
    print(f"无效的颜色: {invalid_colors}")
