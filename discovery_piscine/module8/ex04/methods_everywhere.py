#!/usr/bin/env python3

import sys

def shrink(string): # USE SLICES
    return string[0:8] # Take in a string and display first 8 characters
    
def enlarge(string): #  ADD CHARS TO STRING USING CONCATENATION
    return string + ('Z' * (8 - len(string))) # Take in a string and append 'Z' characters until the string is 8 characters long

strings = sys.argv[1:] # store everything after the script name in an array

for string in strings:
    if len(string) > 8: # if input is more than 8 characters
        print(shrink(string)) # use shrink()
    elif len(string) < 8: # else if input is less than 8 characters
        print(enlarge(string)) # use enlarge()
    else:
        print(string) # else if input is exactly 8 characters display as is
