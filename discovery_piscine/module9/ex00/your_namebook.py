#!/usr/bin/env python3

def array_of_names(persons): # take a dictionary of first and last names
    return [first.capitalize() + " " + last.capitalize() for first, last in persons.items()] 
    # build an array of the full names and capitalise the first letter of each name
    

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier",
}

print(array_of_names(persons))