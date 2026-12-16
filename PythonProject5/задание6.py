try:
    with open("input.txt6", "r", encoding="utf-8") as infile, open("output.txt6", "w", encoding="utf-8") as outfile:
        b = infile.readlines()
        n = int(b[0].strip())
        if len(b[1:]) == n:
            v = "YES"
        else:
            v = "NO"

except ValueError, IndexError:
    v = "ERROR"

with open("output.txt6", "w", encoding="utf-8") as outfile:
    outfile.write(v)