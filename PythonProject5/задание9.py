import os

# Создаем папку simple
os.makedirs("simple", exist_ok=True)

with open("input.txt9", "r", encoding="utf-8") as infile:
    lines = infile.readlines()

# Записываем четные строки в файл внутри папки simple
with open("simple/output.txt9", "w", encoding="utf-8") as outfile:
    for line in lines[1::2]:
        outfile.write(line)