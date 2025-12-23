maxi = 6
increment = 1

def loopit(def_max, def_inc):
    i = 0
    numbers = []
    while i < def_max:
        print(f"At the top i is {i}")
        numbers.append(i)
    
        i = i + 1
        print("Numbers now: ", numbers)
        print(f"At the bottom i is {i}") 
    return(numbers)

numbers = loopit(maxi, increment)
print("The numbers: ")
 
for num in numbers:
    print(num)