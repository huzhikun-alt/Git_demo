import random


def generate_random_int(start=1, end=100, count=1):
    """生成指定范围内的随机整数"""
    return [random.randint(start, end) for _ in range(count)]


def generate_random_float(start=0.0, end=1.0, count=1):
    """生成指定范围内的随机浮点数"""
    return [random.uniform(start, end) for _ in range(count)]


if __name__ == "__main__":
    # 生成 5 个 1-100 的随机整数
    ints = generate_random_int(1, 100, 5)
    print(f"随机整数: {ints}")

    # 生成 5 个 0-1 的随机浮点数
    floats = generate_random_float(0, 1, 5)
    print(f"随机浮点数: {[round(f, 4) for f in floats]}")

    # 生成单个随机数
    print(f"单个随机整数: {random.randint(1, 100)}")
