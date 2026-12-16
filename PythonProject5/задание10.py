from datetime import datetime

with open("input.txt10", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

a = datetime.strptime(lines[0] + ".2023", "%d.%m.%Y")

with open("output.txt10", "w", encoding="utf-8") as out:
    for line in lines[2:]:
        v, n= line.split()
        m = datetime.strptime(n + ".2023", "%d.%m.%Y")

        if (a - m).days > 3:
            out.write(v + "\n")