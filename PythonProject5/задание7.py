with open("input.txt7" , "r", encoding="utf-8") as infile:
    lines = infile.readlines()

with open("input.txt7", "w", encoding="utf-8") as outfile:
    for line in lines:
        if line.strip() != "100":
            outfile.write(line)