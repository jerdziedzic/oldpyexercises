myApples = 4
friendApples = 6
totalApples = myApples + friendApples
print("I have %d apples." %myApples)
print("My friend has %d apples." %friendApples)
print("Together, we have %d apples." %totalApples)
print("I got one more apple!")
myApples = myApples + 1
totalApples = myApples + friendApples
print("I now have %d apples." %myApples)
print("Now we have %d apples altogether!" %totalApples)
moreApples = myApples > friendApples
print ("My friend says he has more apples! That's not even %r!" %moreApples)