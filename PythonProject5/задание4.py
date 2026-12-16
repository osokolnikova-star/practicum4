with open("input.txt4","r", encoding="utf-8") as infile, open("output.txt4","w", encoding="utf-8") as outfile:
    for line in infile:
        if len(line.rstrip("\n")) > 20:
            outfile.write(line)