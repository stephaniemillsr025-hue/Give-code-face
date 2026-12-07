# Python Program
# Cinema Booking System

name = input ("What is your name? ")
age = int (input("How old are you? "))
movie = input ("What movie are you watching? ")
if name == "":
 print ("You forgot your name!")
if movie == "":
 print ("Cannot leave movie slot empty!")

people = int (input("Hopw many people are watching? "))
tickets = int (input("How many tickets are you purchasing? "))
if people == tickets:
 print ("Got it!")
else:
 print ("Not accurate")

if age >= 60:
 price = 40
elif age >= 40:
 price = 50
elif age >= 20:
 price = 30
elif age >= 10:
 price = 20
else:
  price = 10
print ("Your total is = ", price)

total = tickets * price
if people >= 6:
    total = total * 0.9 # Here we break down the discount 

print("Your discounted total is ", total)
