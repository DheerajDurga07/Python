# Using single quotes
name = 'Dheeraj'

# Using double quotes
city = "Visakhapatnam"

# Using triple quotes
message = """Welcome to Python Programming"""

#print(name)
#print(city)
#print(message)
#print(type(name))

#Anything inside "" will be treated as string ,here 26 is an integer but since it "26" therefore it will be a string in python

age="26"
#print(type(age))

#String operations in python 
#1)Concatenation (+)
first_name = "Dheeraj"
last_name = "Durga"
full_name = first_name + " " + last_name

#print(full_name)

#2)Repetition (*)
name = "Python "
#print(name * 3)

#3)Indexing
name = "PYTHON"

#print(name[0])
#print(name[1])
#print(name[2])
#print(name[5])

#4)Slicing
name = "PYTHON"
# print(name[0:3])
# print(name[2:5])
# print(name[1:4])

name = "PYTHON"

# print(name[:3])   # First 3 characters
# print(name[2:])   # From index 2 to end
# print(name[::-1]) # Reverse the string

#5)Membership (in and not in)
message = "Welcome to Python"

# print("Python" in message)
# print("Java" in message)
# print("Java" not in message)

#6)Length (len)
name = "Dheeraj"
# print(len(name))

#String Methods in Python

#A. Changing uppercase and lowercase
name = "hello dheeraj"
# print(name.upper())
# print(name.lower())
# print(name.capitalize())
# print(name.title())
# print(name.swapcase())

#B. Removing spaces
# strip():-Removes spaces from both ends
# lstrip():-Removes spaces from the left side
# rstrip():-Removes spaces from the right side

name = "   Dheeraj   "

# print(name.strip())
# print(name.lstrip())
# print(name.rstrip())

#C. Replacing characters or words
message = "I like Java"

new_message = message.replace("Java", "Python")

# print(new_message)

#D. Finding a word or character
# find():-Returns the position of the first match; returns -1 if not found
# index():-Returns the position of the first match; gives an error if not found
# count():-Counts how many times a character or word appears

message = "Python is easy. Python is powerful."

# print(message.find("Python"))
# print(message.index("easy"))
# print(message.count("Python"))

#EChecking string contents
# isalpha():-Checks whether all characters are alphabets
# isdigit():-Checks whether all characters are digits
# isalnum():-Checks whether all characters are alphabets or numbers
# isspace():-Checks whether all characters are whitespace
# islower():-Checks whether all letters are lowercase
# isupper():-Checks whether all letters are uppercase

name = "Dheeraj"
age = "20"
number = "12345"

# print(name.isalpha())
# print(age.isdigit())
# print(number.isalnum())
# print(name.islower())

# F. Splitting and joining strings
#Splitting
message = "I love Python programming"

words = message.split()

# print(words)

#Join
words = ["I", "love", "Python"]

message = " ".join(words)

# print(message)


