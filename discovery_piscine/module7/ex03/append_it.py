#!/usr/bin/env python3

import sys

if len(sys.argv) > 1: # if user provided input are greater than 1
    for param in sys.argv[1:]:    
        if param.find("ism") != -1: # if input has 'ism' at the end just display it
            print(param) # display that input
        else: 
            print(f"{param}ism") # otherwise add 'ism' to the end and display that.
else:
    print("none") # otherwise display 'none'