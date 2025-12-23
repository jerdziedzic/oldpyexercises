# Exercise 3: exception handling - first try

try:
   fh = open("C:/Temp/XXXinput.txt", "r", encoding="ascii")
except OSError as e:
   print("error %d reading file %s" % (e.errno, e.filename))
   quit

numWords = 0
for line in fh:
   words = line.split()
   numWords += len(words)
fh.close()

print("I got %d words" % numWords)