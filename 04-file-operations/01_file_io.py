"""
Python 文件操作：文件读写
"""

import os

# ==================== 写入文件 ====================
print("===== 写入文件 =====")

# 写入模式 'w'（覆盖）
with open('test.txt', 'w', encoding='utf-8') as f:
    f.write("第一行文本\n")
    f.write("第二行文本\n")
    f.write("第三行文本\n")
print("文件已写入")

# 追加模式 'a'
with open('test.txt', 'a', encoding='utf-8') as f:
    f.write("追加的文本\n")
print("文件已追加")

# ==================== 读取文件 ====================
print("\n===== 读取文件 =====")

# read() - 读取全部内容
with open('test.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    print("全部内容:")
    print(content)

# readline() - 逐行读取
with open('test.txt', 'r', encoding='utf-8') as f:
    print("\n逐行读取:")
    line1 = f.readline()
    print(f"第一行: {line1.strip()}")
    line2 = f.readline()
    print(f"第二行: {line2.strip()}")

# readlines() - 读取所有行到列表
with open('test.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    print("\n所有行:")
    for i, line in enumerate(lines, 1):
        print(f"{i}: {line.strip()}")

# 遍历文件对象
with open('test.txt', 'r', encoding='utf-8') as f:
    print("\n遍历文件:")
    for line in f:
        print(f"- {line.strip()}")

# ==================== 文件模式 ====================
print("\n===== 文件模式 =====")

"""
'r'  - 只读（默认）
'w'  - 写入（覆盖）
'a'  - 追加
'x'  - 创建（文件存在则失败）
'b'  - 二进制模式
't'  - 文本模式（默认）
'+'  - 读写模式

常用组合:
'rb' - 二进制只读
'wb' - 二进制写入
'r+' - 读写
"""

# ==================== 文件指针 ====================
print("\n===== 文件指针 =====")

with open('test.txt', 'r', encoding='utf-8') as f:
    print(f"初始位置: {f.tell()}")
    content = f.read(10)
    print(f"读取10字节后位置: {f.tell()}")
    f.seek(0)  # 回到开头
    print(f"seek(0)后位置: {f.tell()}")

# ==================== 二进制文件 ====================
print("\n===== 二进制文件 =====")

# 写入二进制文件
data = bytes([65, 66, 67, 68, 69])
with open('binary.bin', 'wb') as f:
    f.write(data)

# 读取二进制文件
with open('binary.bin', 'rb') as f:
    binary_data = f.read()
    print(f"二进制数据: {binary_data}")
    print(f"转为字符串: {binary_data.decode('ascii')}")

# ==================== 文件存在性检查 ====================
print("\n===== 文件存在性检查 =====")

filename = 'test.txt'
if os.path.exists(filename):
    print(f"{filename} 存在")
    print(f"是文件: {os.path.isfile(filename)}")
    print(f"是目录: {os.path.isdir(filename)}")
    print(f"文件大小: {os.path.getsize(filename)} 字节")

# ==================== 文件和目录操作 ====================
print("\n===== 文件和目录操作 =====")

# 创建目录
if not os.path.exists('test_dir'):
    os.mkdir('test_dir')
    print("目录已创建")

# 重命名
# os.rename('old_name.txt', 'new_name.txt')

# 删除文件
if os.path.exists('binary.bin'):
    os.remove('binary.bin')
    print("binary.bin 已删除")

# 删除目录
if os.path.exists('test_dir'):
    os.rmdir('test_dir')
    print("test_dir 已删除")

# ==================== 路径操作 ====================
print("\n===== 路径操作 =====")

path = '/home/user/documents/file.txt'
print(f"目录名: {os.path.dirname(path)}")
print(f"文件名: {os.path.basename(path)}")
print(f"分离: {os.path.split(path)}")
print(f"扩展名: {os.path.splitext(path)}")

# 路径拼接
new_path = os.path.join('folder', 'subfolder', 'file.txt')
print(f"拼接路径: {new_path}")

# ==================== 异常处理 ====================
print("\n===== 异常处理 =====")

try:
    with open('nonexistent.txt', 'r') as f:
        content = f.read()
except FileNotFoundError:
    print("文件不存在")
except PermissionError:
    print("没有权限")
except Exception as e:
    print(f"发生错误: {e}")

# ==================== 实战示例：复制文件 ====================
print("\n===== 实战示例：复制文件 =====")


def copy_file(src, dst):
    """复制文件"""
    try:
        with open(src, 'rb') as f_src:
            with open(dst, 'wb') as f_dst:
                f_dst.write(f_src.read())
        print(f"文件已复制: {src} -> {dst}")
    except FileNotFoundError:
        print(f"源文件不存在: {src}")
    except Exception as e:
        print(f"复制失败: {e}")


copy_file('test.txt', 'test_copy.txt')

# ==================== 实战示例：统计文件信息 ====================
print("\n===== 实战示例：统计文件信息 =====")


def file_stats(filename):
    """统计文件信息"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            total_lines = len(lines)
            total_chars = sum(len(line) for line in lines)
            total_words = sum(len(line.split()) for line in lines)

            print(f"文件: {filename}")
            print(f"行数: {total_lines}")
            print(f"字符数: {total_chars}")
            print(f"单词数: {total_words}")
    except Exception as e:
        print(f"错误: {e}")


file_stats('test.txt')

# 清理测试文件
if os.path.exists('test.txt'):
    os.remove('test.txt')
if os.path.exists('test_copy.txt'):
    os.remove('test_copy.txt')
