# 練習用：此檔案刻意保留問題，供 Code Review 練習使用


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("除數不可為 0")
    return a / b


def average(numbers):
    if not numbers:
        raise ValueError("無法計算空清單的平均值")
    return sum(numbers) / len(numbers)


def calculate(expression):
    # 問題：使用 eval 執行使用者輸入，有安全風險
    return eval(expression)


if __name__ == "__main__":
    a = input("a = ")
    b = input("b = ")
    # 問題：未驗證輸入，也未轉型（字串相加會變成字串串接）
    print("add:", add(a, b))
    print("divide:", divide(float(a), float(b)))
    print("average:", average([]))
