v = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open("input.txt8", "r", encoding="utf-8") as infile:
    n = [int(line.strip())
         for line in infile if line.strip()] #читае# м все строки и превращаем каждую в целое числ

with open("output.txt8", "w", encoding="utf-8") as outfile:
    s = 0
    for days in v:
        # Берем кусочек списка (срез) за текущий месяц
        m = n[s : s + days]
        # Считаем среднее арифметическое за месяц
        t = sum(m) / days
        outfile.write(str(t) + "\n")
        # Сдвигаем начало отсчета на следующий месяц
        s += days