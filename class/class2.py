# chap 1 create first print program!
print("Hello, World!")

#chap 2 created variable for string!
name = "Mark"
print(name)
'''In python Variable names can't have spaces in them.
 for example:
country of origin = USA
is not a legal variable name.It should be …'''
countryoforigin ="USA"
# but ideal type is using underscored it better for readability…
country_of_origin = "USA"
print(country_of_origin)

#chap 3 created variable for numbers!
age = 25
new_age = age + 1
print(new_age)

# assigning numbers to variables!
original_num = 23
num_to_be_added = 7
new_num = original_num + num_to_be_added
print(new_num)

# chap 4 perform basic arithmetic operations!

#'we already used Python to make some simple calculations, like 2 + 2.
#The programming term for a calculation is math expression. Familiar operators
#in math expressions are + (add), - (subtract), * (multiply), and / (divide).
#As you've seen, instead of assigning a number to a variable…

#CASE1: addition!
popular_nuber = 4
sum = 2+2
print(sum)

#CASE2: subtraction!
loss = 12-24
print(loss)

#CASE3: multiplication!
dozen = 3*12
print(dozen)

#CASE4: division!
half = 12/2
print(half)

#addition in float!
Num = 0.24
total = Num + 100
print(total)

# chap 5 Variable Names Legal and Illegal!

'''There are three rules about naming a variable in python:
1. You can't enclose it in quotation marks.
2. You can't have any spaces in it.
3. It can't be a number or begin with a number.
In addition, a variable can't be any of Python's reserved words, also known as
keywords—the special words that act as programming instructions, like print.
Here’s a list of them.
and
as
assert
break'''
'''A variable name can contains only lowercase letters, uppercase letters,
numbers, and underscores.
Though a variable name can't be any of Python's keywords, it can
contain any of those keywords.
Capital letters are fine, but be careful. Variable names are case-sensitive'''
# for example!
r = "rose"
R = "ROSE" # both are different variable!

# chap 6 perform action using modulud operation!
modulus_operator = 10 % 3
print(modulus_operator)

# chap 7 eliminating embiguity!
total_cost = 1 +(3*4)
print(total_cost)
sum2 =(4*2) * (4+2)  #((2*4) * 4)+2 ans = 34
print(sum2)

# chap 8 concatenation of 2 string!
print("the sum of 2 plus 2 is" + " 4")
# 2nd method!
greeting ="hello"
Greeting =" world"
whole_greeting = greeting + Greeting
print(whole_greeting)

# chap 9 if else statement!
animal = "dog"
if animal == "cat":
    print("yes! it's a cat")
else:
    print("no it's not a cat")

#Comparison operators!
'''Let's talk a little more about ==. It's a type of comparison operator, specifically it's
the equality operator.'''
# chap 10 example of comparison operator!
full_name = "Mark Myers"
if full_name == "Mark" + " " + "Myers":
    print("yes! it's a match")

# other comparison operators are:
#  != (not equal), > (greater than),
#  < (less than),
#  >= (greater than or equal to),
#  <= (less than or equal to)
if "Rose" != "rose":
 print("because its a not equal operator")

if 5 > 3:
 print("5 is greater than 3")

 if 6 < 8:
  print("6 is less than 8")

if 7 >= 7:
     print("7 is equal to 7 ")

if 8 <= 19:
       print("8 is less than 19 ")

# chap 11 example of else and elif statement!
species = "cat"
if species == "cat":
 print("Yep, it's cat.")
elif species == "dog":
 print("Nope, not cat.")
else:
 print("It's something else.")


# chap 12 Testing sets of conditions!
age = 25
res = "U.K."
if age > 65 or age < 21 and res == "U.K.":
   print("you are eligible for applying for this job")
else:
   print("sorry! you are not eligible for applying for this job")
#In the following code, if the subject is over 65 and a U.K. resident, it's a pass.  

# chap 13 if statement nested!
x = y = 5
a = b = 15
c = d = 30
e = f = 35
g = h = 50
if (x == y or a == b) and c == d:
   print(g == h)
else:
   print(e == f)

# chap 14 comment in python!
#Comments are lines of text in your code that Python ignores.
# we can comment any line by starting it with a hash mark (#).
# but to comment multiple lines we can use ''' ''' or """ """.
'''This is a comment'''
"""This is also a comment"""

# chap 15 lists in python!
fruits = ["apple", "banana", "cherry"]
print(fruits)
# access item in list!
print("its a " + fruits[2])
# chap 16 add item in list!
fruits.append("orange")
print(fruits)
# another method to add item in list!
'''There's an alternative way to append.
It allows you to add one or more elements to a list.''' 
fruits = fruits + ["Watermelon", "Custard apple"]
print(fruits)

'''As in the append statement, the insert statement begins with the list
name, followed by a dot:'''
#insert item in list!
fruits.insert(0, "Kiwi")
print(fruits)

# chap 17 Taking slices out of a list!
#slice is a specific part of items which is taken out of a list.
print(fruits[1:4])

# chap 18 Deleting and removing elements from a list!
#The del statement removes an element at a specific index.
del fruits[0]
print(fruits)
# whereas the remove method removes an element by value.
fruits.remove("banana")
print(fruits)

# chap 19 popping elements from a list!
#The pop method which removes the last element in a list and returns it.
# but we can also specify the index of the element to be popped.
fruits = fruits.pop()
print(fruits)

new_fruit = ["apple", "banana", "cherry"]
#fruits.append(new_fruit)
latest_fruit = new_fruit.pop(1)
print(latest_fruit)

# by using this method you can pop an element off a list and append it to another list:
new_fruit.append(latest_fruit)
latest_fruit= new_fruit.pop(1)
print(new_fruit)

# chap 20 tuple in python!
#A tuple is like a list, but you can't change its values.
states_in_order_of_founding = ("Delaware","Pennsylvania", "New Jersey", "Georgia")
print(states_in_order_of_founding)
# access item in tuple!
print(states_in_order_of_founding[2])

# chap 21 for loop in python!
'''There is a list of clean cities,
if Python finds a match, there's no point in continuing the loop. So you stop the
loop by adding a break statement:'''
cleanest_cities = ["islamabad", "Murre", "Tucson", "Great Falls", "Honolulu"]
city_to_check = "Murre"
for a_clean_city in cleanest_cities:
  if city_to_check == a_clean_city:
   print("It's one of the cleanest cities")
   break

# chap 22 for loops nested
'''to generate a list of names for future rap
stars. To make things easy, we'll start by making separate lists of some first
names and last names by using for loops nested.'''

first_name = ["red", "big", "tasty"]
last_name = ["apple", "banana", "cherry"]
for x in first_name:
  for y in last_name:
    print(x, y)

'''the message Enter the name of a city: displays
on the user's screen. Python then waits for the user to type a city name and press Enter 
then the typed value is stored in input field!.'''
# chap 23 user input in python!
#city = input("Enter the name of a city: ") # u can customized it by using int or float!
#city = input(int("Enter the name of a city: "))
# city = input(float("Enter the name of a city: "))

# chap 24 case changing method in python!
city = ["New York", "los angeles", "chicago"]   
#print(city[0].lower()) 
#city = city[0].lower() #for lower case!
#print(city)
#city = city[1].upper() #for upper case!
#print(city)
city = city[2].title() #for title case!
print(city)

# chap 25,26 dictnary in python!
dictionary = {"name": "John", "age": 30, "city": "New York"}
# chap 27 pick value in dictionary!
age_dic = dictionary["age"]
print(age_dic)

# chap 28 number or string both assign in dictionary!
key_also_number = {1: "apple", 2: "banana"}
print(key_also_number[2])
value_also_number = {"one": 1, "two": 2}
print(value_also_number["one"])

# chap 29 add new pair in dictionary!
dictionary["adress"] = "5th avenue New York"
print(dictionary)

# chap 28 update value in dictionary!
dictionary["age"] = 28
print(dictionary)

# chap 30 delete pair in dictionary!
del dictionary["city"]
print(dictionary)

# changing value in dictionary!
dictionary["name"] = "Doe"
print(dictionary)

# chap 31 looping through values in dictionary!
# access keys in dictionary!
customer_29876 = {"first name": "David", "last name": "Elliott", "address": "4803 Wellesley St."}
print(customer_29876["first name"])
print(customer_29876["last name"])
print(customer_29876["address"])

# chap 32 access values in dictionary!
for value in customer_29876.values():
    print(value)
# chap 33 access keys in dictionary!
for key in customer_29876.keys():
    print(key)

'''Here's the code for looping through the dictionary and access all the keys
and values:'''
for each_key, each_value in customer_29876.items():
 print("The customer's " + each_key + " is " + each_value)

# chap 34 create a list in dictionary!
customers = [
    { "customer id": 0, "first name": "John", "last name": "Ogden", "address": "301 Arbor Rd." },
    { "customer id": 1, "first name": "Ann", "last name": "Sattermyer", "address": "PO Box 1145" },
    { "customer id": 2, "first name": "Jill", "last name": "Somers", "address": "3 Main St." }
]
print(customers)

# chap 35 get info out of list of dictionary!
customer_adress= customer_29876
new_adress = customer_adress["address"]
print(new_adress)

# chap 36 append new dictionary in list of dictionary!
new_customer = { "customer id": 3, "first name": "moiz", "last name": "khan", "address": "5 B street" }
customers.append(new_customer)

# chap 37 creating a dictionary that contain lists!
person = {"first name":"saim","last name":"khan","address": "25 b street"
          ,"favourite fruits": ["apple", "banana", "cherry"],}
print(person)

# chap 38 get info out of list within a dictionary!
if "mango" in person["favourite fruits"]:
    print("yup mango is in the list")
elif "banana" in person["favourite fruits"]:
    print("yup banana is avaliable in the list")
elif "apple" in person["favourite fruits"]:
    print("yeah! apple is in the list")

# chap 39 create dictionary within a dictionary!
customers = [
    { "customer id": 0, "first name": "John", "last name": "Ogden", "address": "301 Arbor Rd." },
    { "customer id": 1, "first name": "Ann", "last name": "Sattermyer", "address": "PO Box 1145" },
    { "customer id": 2, "first name": "Jill", "last name": "Somers", "address": "3 Main St." }
]
# chap 40 get info out of dictionary within a dictionary!
print(customers[2])
print(customers[2]["address"])

# chap 41 function in python!
def add_two_numbers():
    num1 = 2
    num2 = 3
    sum = num1 + num2
    print(sum)
add_two_numbers()

# chap 42 function passing them information!
def add_two_numbers(num1, num2):
    sum = num1 + num2
    print(sum)
add_two_numbers(4, 5)

#chap 43 function passing them information in a different way!
def hello(name, age):
    print("Hello " + name + " your age is " +(age))
hello(name="Rimsha",age="25")

# chap 44 function assigning a default value to a parameter!
def calc_marks(total_marks, marks_obtained):
    print((marks_obtained/total_marks)*100)
calc_marks(total_marks = 100 , marks_obtained = 85)

# chap 45 function mixing positional and keyword arguments!
def greet(first_name, last_name):
    print("Hello " + first_name + " " + last_name)
greet("sara", last_name="khan")
# part 2: access dictionary value by passing key name to function!
customers = [
    { "customer_id": 0, "first name": "John", "last name": "Ogden", "address": "301 Arbor Rd." },
    { "customer_id": 1, "first name": "Ann", "last name": "Sattermyer", "address": "PO Box 1145" },
    { "customer_id": 2, "first name": "Jill", "last name": "Somers", "address": "3 Main St." }
]
def find_customer_detail(customers,customer_id,address):
    print(customers[1][address])
find_customer_detail(customers,1,"address")

# chap 46  function dealing with unknown number of arguments!
def game_result(winner, score):
    print("The winner is " + winner)
    print("The score is " + score)
game_result("Ali", "250-3")

# chap 47 function passing information back from them! 
def calc_marks(total_marks,marks_obtained):
    return ((marks_obtained/total_marks)*100)
print(calc_marks(100,90))

# chap 48 using function as variable!
def add_two_numbers(num1, num2):
    return num1 + num2
sum=add_two_numbers(4, 5)
print(sum)

# chap 49 function local and global variables!
# A variable that’s created outside a function is a global variable.
I_say = "Hello"  # Hello is a global variable
# A variable that’s created inside a function is a local variable.
def my_function():
    I_say = "Hello"  # Hello is a global variable
    print(I_say)
my_function()
#print(I_say) # this will give error because its a local variable!

# chap 50 function within a function!
def function():
    say_hello = "Hi"
    now_it_say(say_hello)
def now_it_say(say_hello):
    print(say_hello)
function()

# chap 51 for loop in python!
cleanest_cities = ["Karachi", "Islamabad", "Lahore","Quetta", "Peshawar"]
city_to_check = "Sialkot"
for a_clean_city in cleanest_cities:
  if city_to_check == a_clean_city:
      print("It's one of the cleanest cities")
  else:
    print("It's not a cleanest city")

# chap 52 while loop with setting a flag in python!
'''keep_looping = True
while keep_looping == True:
 user_input = input("Enter a city, or q toquit:")
if user_input != "q":
 for a_clean_city in cleanest_cities:
  if user_input == a_clean_city:
   print("It's one of the cleanest cities")
  break
else:
 keep_looping = False'''

#chap 53 create a class in python!
# first line of code that defines a class is the class statement. 
# its start the keyword class with parentheses() and colon:
class Person():
# chap 54 start to build the structure of the class by adding a special method named __init__().
# The __init__() method is a special method that Python runs automatically whenever we create an instance based on the Dog class.
    def __init__(self, name, age):
# chap 55 classes a bit of housekeeping!
# The self parameter is a reference to the current instance of the class,
#  and is used to access variables that belong to the class.
        self.name = name
        self.age = age
# chap 56 creating an instance of a class!
# person1 is a unique instance of the Person class.
# and anum and 36 are arguments that are passed to the __init__() method.
person1 = Person("anum", 36) 

# chap 57 accessing attributes in a class!
# To access the attributes of an instance, you use unique instance attribute with dot notation
#  in name argument in print statement.
class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age
person1 = Person("anum", 36)
print(person1.name)

# chap 58 getting info out of instance classes!
print(person1.age) # its give as to access age value through instance!

# chap 59 creating functions in a class!
class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self, insured=False):
        print(f"Hello {self.name}, age {self.age}. Insured: {insured}")

person1 = Person("anum", 36)
person1.greet(insured=True)

# chap 60 coding a method in a class!
class Patient():
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def say_if_minor(self):
        if self.age < 21:
            print(self.first_name +" " +self.last_name + " " +"is a minor")
patient1 = Patient("sara", "khan", 19)
patient1.say_if_minor()

# chap 61 modifying attributes in a class!
class Patient():
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def say_if_minor(self):
        if self.age < 21:
            print(self.first_name +" " +self.last_name + " " +"is a minor")
    def change_last_name(self, new_last_name):
        self.last_name = new_last_name
patient1 = Patient("sara", "khan", 19)
patient1.change_last_name("Alikhan")# changing last name through def function class!
patient1.say_if_minor()

# chap 62 Data files in python!
# A data file is a file that contains information that your program needs to work with.
with open("whatever.txt", "w") as file_to_work_with:
# You can write to the file here, for example:
    file_to_work_with = open("whatever.txt", "w")

with open("data/whatever.txt", "w") as file_to_work_with:
# You can write to the file here, for example:
 with open("whatever.txt", "w") as f:

# chap 63 storing reading data from a  data file in python!
#1st method!
# we use w to write data to a file and if the file doesn't exist, Python creates it.
  with open("greet.txt", "w") as f:
    f.write("Hello, World!")
#2nd method! 
#storing data in variable and then write it to a file through f.write()!
greeting = "Hello, World!"
with open("greet.txt", "w") as f:
    f.write(greeting)

# chap 64 retriving data or reading entire file in data files in python!
# we use r to read the entire contents of a file and access throughit by f.read() method .
with open("greet.txt", "r") as f:
    text = f.read()
    print(text)
# chap 65 append data to a data files in python!
# we use a to append data to a file and if the file doesn't exist, Python creates it.
# /n is used to add a new line so text will move on next line!
with open("greet.txt", "a") as f:
    f.write("\nHello, Universe!")

# chap 66 import csv file reader in python!
import csv
with open("competitions.csv", "r") as f:
   contents_of_file = csv.reader(f)

# chap 68 reading data from csv file in python!
# we can loop through the contents of the file by storing it in a contents_of_f 
# line by line , adding each line to a list using a for loop:
with open("competitions.csv") as f:
    contents_of_f = csv.reader(f)
    potter_competitions = []
    for each_line in contents_of_f:
        potter_competitions += each_line
    print(potter_competitions)

# chap 69 picking info out of data files to csv file in python!
target = input("Enter a competition to search for: ")
index_number_of_target = potter_competitions.index(target)
index_number_of_year = index_number_of_target + 1
year_of_target = potter_competitions[index_number_of_year]
print("The competition took place in"+ year_of_target)

# chap 70 loading info into csv file!
# part 1: create and write data to csv file!
import csv
with open("whatever.csv", "w", newline='') as f:

#chap 71 loading info into csv file!
# part 2: create and write data to csv file!
    data_handler = csv.writer(f, delimiter=',')

#chap 72 loading info into csv file!
# part 3: create and write data to csv file!
    data_handler.writerow(["First Name", "Last Name", "Age"])
    data_handler.writerow(["nisha", "jabbar", 28])
    data_handler.writerow(["kanwal", "nasir", 36])

# chap 73 appending rows into csv file!
# we use a instead of w to append data to a file and
# if the file doesn't exist, Python creates it.
import csv
with open("whatever.csv", "a", newline='') as f:
    data_handler = csv.writer(f, delimiter=',')
    data_handler.writerow(["sara", "khan", 19])
    data_handler.writerow(["ali", "khan", 25])

# chap 74 save a python list or dictionary in a json file!
import json
# part 1: create and write data to json file!
# 1st method!
alphabet = ["a", "b", "c", "d"]
with open("alphabet.json", "w") as f:
    json.dump(alphabet, f)
# 2nd method!
# if u want to store dictionary in json file!
person = {"first name": "yusra", "last name": "Dawood", "age": 25}
with open("person.json", "w") as f:
    json.dump(person, f)

# chap 75 read a python list or dictionary from a json file!
import json
# part 2: read data from json file!
with open("alphabet.json", "r") as f:
    alphabet = json.load(f)
    print(alphabet)

# chap 76 planing for things to go wrong!
# part 1: try and except block in python!
try:
   filename = input("Enter the name of a file: ")
   with open(filename) as f:
       print(f.read())
except FileNotFoundError:
    print("Sorry,that"+ filename + "doesn't exist.")

# chap 77 A more practical example of exception handling in python!
while True:
     try:
       filename = input("Enter the name of a file: ")
       with open(filename) as f:
           print(f.read())
           break  
     except FileNotFoundError:
        print("Sorry,that"+ filename + "doesn't exist.")
            
