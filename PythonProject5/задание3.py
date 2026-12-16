with open("input.txt3","r", encoding="utf-8") as infile, open("output.txt3","w", encoding="utf-8") as outfile:
    for line in infile:
        if line.strip():
          outfile.write(line[0])