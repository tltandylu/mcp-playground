# 練習用：此檔案刻意保留問題，供 Code Review 練習使用


def read_file(path):
    # 問題：開檔沒用 with、未處理 FileNotFoundError、未指定 encoding
    f = open(path)
    content = f.read()
    f.close()
    return content


def write_file(path, data):
    # 問題：開檔沒用 with，寫入失敗時檔案不會關閉
    f = open(path, "w")
    f.write(data)
    f.close()


def append_line(path, line):
    # 問題：檔案從未關閉（資源洩漏）
    f = open(path, "a")
    f.write(line + "\n")


def count_lines(path):
    # 問題：提早 return，檔案沒關閉
    f = open(path)
    return len(f.readlines())


def read_config(path):
    # 問題：吞掉所有例外，錯誤被隱藏
    try:
        f = open(path)
        return f.read()
    except:
        pass


if __name__ == "__main__":
    write_file("demo.txt", "hello")
    append_line("demo.txt", "world")
    print(read_file("demo.txt"))
    print(count_lines("demo.txt"))
    print(read_file("not_exist.txt"))
