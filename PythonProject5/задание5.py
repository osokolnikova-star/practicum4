try:
   with open("input.txt5", "r", encoding="utf-8") as infile:
    a, d, c = map(int, infile.read().split())
    n = str(a / d +c)

except ValueError: #не числ
    n = "data error"
except ZeroDivisionError: #дел 0
    n = "division by 0"

with open("output.txt5", "w", encoding="utf-8") as outfile:
    outfile.write(n)