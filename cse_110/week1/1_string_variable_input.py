# NOTES 
# - STRING: its a sequence of characters that's used to represent text
# - VARIABLE: Its a container that can store information that can be used throught the program. 
# - INPUT: This is a "Function" just like "print" 

print("Welcome to CSE 110!")
print()
print("This is going to be a great course.")
print ()

#-------------------------------------------------------------------------------------------------------------------------------

name = "Bob" #------> String / When using the double quotes is the way we tell the python that we want to store a string in
             # the name variable

age = 24 #------> Number variable / We do not use double quotes becauser its a variable and not a string and we cannot do math
         # with strings, only with variables. 

print(name)
print (age)

age = 34 #------> Notice that this variable didn't change the first one and didn't copy it as well. That is because code runs
         # sequentially from top to botton. 

print(age)

print(f"Your name is {name}.") #-----> "f" string it gives us the hability to manipulate how we want the strings to be display. 
print(f"Your age is {age}.")

print(f"Hello {name}, you are {age} years old")


place = input("Where are you from? ") #-----> Whenever you call a function you put parentheses after it 
vacation_place = input("Where do you want to go on vacation? ")

print (f"You are from {place}")
print (f"You want to go to {vacation_place}")

