file = "file.txt"
with open(file, "wb") as fic:
	for i in range(10000):
		fic.write( bytes ( str(i) + ": " + chr(i) + "\t", "utf-32") )
		

print(" end ")