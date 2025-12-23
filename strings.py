sentence = "My " + "grandmother " + "baked " + "today "
backpack = "backpack"
tonguetwister = "Peter Piper picked a peck of pickled peppers"
splitList=tonguetwister.split(' ')

print (sentence)
print (backpack[4])
print (backpack[0:4])
print (tonguetwister)

tonguetwister = tonguetwister.replace("peppers", "potatoes")

print (tonguetwister)
print ("-".join(tonguetwister))