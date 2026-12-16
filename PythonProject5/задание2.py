with open("input.txt2", "r", encoding="utf-8") as infile, open("output.txt2", "w", encoding="utf-8") as outfile:
    for a in infile:
        if a.lower().startswith("a"):
            outfile.write(a)