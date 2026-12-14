# 練習用：此檔案刻意保留問題，供 Code Review 練習使用


def read_file(path):
    # 問題：未處理 FileNotFoundError、未指定 encoding
    with open(path) as f:
        return f.read()


def write_file(path, data):
    with open(path, "w") as f:
        f.write(data)


def append_line(path, line):
    with open(path, "a") as f:
        f.write(line + "\n")


def count_lines(path):
    with open(path) as f:
        return len(f.readlines())


def read_config(path):
    # 問題：吞掉所有例外，錯誤被隱藏
    try:
        with open(path) as f:
            return f.read()
    except:
        pass


if __name__ == "__main__":
    write_file("demo.txt", "hello")
    append_line("demo.txt", "world")
    print(read_file("demo.txt"))
    print(count_lines("demo.txt"))
    print(read_file("not_exist.txt"))
