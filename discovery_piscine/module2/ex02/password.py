#!/usr/bin/env python3

password = "Python is awesome"  #hard code password
input_pass = input("Enter password: ") #store user input

if input_pass != password: #check if user input is not the same as the stored password and deny entry
    print("ACCESS DENIED")
else: #otherwise the passwords are the same and then grant entry
    print("ACCESS GRANTED")

