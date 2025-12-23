# Exercise 1: opening and using a file

fh = open("C:/Temp/input.txt", "r", encoding="ascii")
for line in fh:
   print("read: %s" % line, end="")
fh.close()