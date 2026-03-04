#!/usr/bin/env python3

def find_the_redheads(family): # Take a dictionary as a parameter.
    return [name for name, colour in family.items() if colour == "red"] # Unpack each tuple in the dictionary into two seperate variables; name and colour
                                                                        # Filter names where colour is 'red' and return those in a new list

dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red",
}

print(find_the_redheads(dupont_family))



""" LONGER VERSION OF THE SAME LOGIC

def find_the_redheads(dupont_family):
    redheads = []
    for name, colour in dupont_family.items():
        if colour == "red":
            redheads.append(name)
    return redheads 
"""