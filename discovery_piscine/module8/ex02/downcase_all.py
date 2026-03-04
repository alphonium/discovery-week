#!/usr/bin/env python3

import sys

def downcase_it(text):
    return text.lower() # return input string as lowercase

params = sys.argv[1:] # store everything after the script name in an array

if not params: 
       print("none") # if empty display 'none'
else:
      for param in params: # iterate through the array
            print(downcase_it(param)) # pass individual parameter item to function

