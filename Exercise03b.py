# Exercise 3: exception handling - first try

numWords = 0
try:
   with open("C:/Temp/input.txt", "r", encoding="ascii") as fh:
      for line in fh:   
         words = line.split()
         numWords += len(words)
except OSError as e:
   print("error %d reading file %s" % (e.errno, e.filename))
   
print("I got %d words" % numWords)