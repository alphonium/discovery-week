#!/usr/bin/env python3

first_number = int(input("Enter the first number: ")) #store 1st user input as integer
second_number = int(input("Enter the second number: ")) #store 2nd user input as integer
result = first_number * second_number #multiple the two numbers together and store
print(f"{first_number} x {second_number} = {result}") #display equation of the two numbers
if result > 0: #check if greater than zero and thus positive
    print("The result is positive.") 
elif result < 0: #check if less than zero and thus negative
    print("The result is negative.") 
else: #otherwise it is zero and is (allegedly) both
    print("The result is both positive and negative.") # Argh - There we go again with the awful grammar!!  I'm so triggered you could load me with bullets!
