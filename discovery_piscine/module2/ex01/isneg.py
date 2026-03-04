6#!/usr/bin/env python3

user_number = int(input("Enter a number: ")) #store user input number
if user_number > 0: #check if greater than zero
    print("This number is positive.") #if it is then it's positive
elif user_number < 0: #or if it is less than zero
    print("This number is negative.") #then the number is negative
else:
    print("This number is both positive and negative.") #otherwise the number is zero
     # Technically zero is neither positive nor negative, but I have displayed the requested output even though it grates on my brain 	
