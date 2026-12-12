x = 2
print(x == 2)
print(x == 3)
print(x < 3)

Name = "Queen"
Age = 23
if Name == "Queen" and Age == 23:
    print("your name is Queen and you are also 23 years old")
    
if Name == "Queen" or Name == "Eddi":
    print("Your name is either Queen or Eddi")
    
if Name in ["Queen", "Eddi"]:
    print("Your name is either Queen or Eddi in the list")
    
statement = False   
another_statement = True
if statement is True:
    
    pass
elif another_statement is True:
    
    pass
else:
    
    pass

x = 2
if x == 2:
    print("X equals two!")
else:
    print("X does not equal two!")
    
    
x = [1,2,3]
y = [1,2,3]
print(x == y)
print(x is y)

print(not False)
print((not False) == (False))