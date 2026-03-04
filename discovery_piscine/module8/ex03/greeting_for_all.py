#!/usr/bin/env python3

def greetings(name="noble stranger"): # take in the name or use default salutation if blank
    if isinstance(name, str): # check to see if the instance of name is a string 
        print(f"Hello, {name}.") # if so continue to display the greeting and name
    else:
        print("Error! It was not a name") # if not a string, display an error

greetings("Alexandra")
greetings("Wil")
greetings()
greetings(42)