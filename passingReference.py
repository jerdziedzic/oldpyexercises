def eggs(someParameter):
    someParameter.append('Hello')
    
spam = [1, 2, 3]
eggs(spam)  # List id remains the same whether referenced inside or outside the function
print(spam)