#!/usr/bin/env python3

user_number = int(input("Enter a number less than 25: "))
if user_number > 25:
    print("Error") 
else:
    while user_number <= 25:
        print(f"Inside the loop, my variable is {user_number}") 
        user_number += 1 # update conditional
