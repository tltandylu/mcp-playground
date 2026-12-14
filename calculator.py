# 練習用：此檔案刻意保留問題，供 Code Review 練習使用


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # 問題：未處理除以零
    return a / b


def average(numbers):
    # 問題：空清單時會除以零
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
