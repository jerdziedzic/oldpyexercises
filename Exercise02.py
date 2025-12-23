# Exercise 2: counting words in a file

fh = open("C:/Temp/input.txt", "r", encoding="ascii")
numWords = 0
for line in fh:
   words = line.split()
   numWords = numWords + len(words)
   
print("I got %d words" % numWords)
fh.close()