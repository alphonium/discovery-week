#!/usr/bin/env python3

user_number = int(input("Enter a number: "))
count = 0
while count <= 9:
	print(f"{count} x {user_number} = {count * user_number}") 
	count += 1
