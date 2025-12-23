# Exercise 4: word frequency counter

import collections

try:
   fh = open("C:/Temp/input.txt", "r", encoding="ascii")
except OSError as e:
   print("error %d reading file %s" % (e.errno, e.filename))
   quit()
      
numWords = 0
wordFreq = collections.Counter()
for line in fh:   
   words = line.split()
   numWords += len(words)
   for word in words:
      wordFreq[word] += 1
fh.close()
   
print("I got %d words" % numWords)
for key in sorted (wordFreq.keys()):
   print("key %-12s found %2d times" % (key, wordFreq[key]))
print("Order by frequency descending")
for key in sorted(wordFreq, key=wordFreq.get, reverse=True):
   print ("key %-12s found %d times" % (key, wordFreq[key]))