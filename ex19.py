# Define the function that prints attributes of cheese and crackers
def cheese_and_crackers(cheese_count, boxes_of_crackers):
    print(f"You have {cheese_count} cheeses!")
    print(f"You have {boxes_of_crackers} boxes of crackers!")
    print(f"Man, that's enough for a party!")
    print(f"Get a blanket.\n")

# Call the cheese_and_crackers function with fixed numbers    
print("We can just give the function numbers directly:")
cheese_and_crackers(20, 30)

# Call the cheese_and_crackers function with defined variables   
print("OR, we can use variables from our script:")
amount_of_cheese = 10
amount_of_crackers = 30
    
cheese_and_crackers(amount_of_cheese, amount_of_crackers)

# Call the cheese_and_crackers function with mathematical calculations    
print(f"We can even do math inside too:")
cheese_and_crackers(10 + 20, 5 + 6)

# Call the cheese_and_crackers function with a combination of variables and math
print(f"And we can combine the two, variables and math:")
cheese_and_crackers(amount_of_cheese + 100, amount_of_crackers + 1000)
cheese_and_crackers(amount_of_cheese + 100, amount_of_crackers + 1000)