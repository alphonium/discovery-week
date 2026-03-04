#!/usr/bin/env python3

def average(class_name):
    grades = []
    for name, score in class_name.items(): # iterate through the dictionary items 
        grades.append(score) # store the score variable in the grades list
    avg = sum(grades) / len(grades) # work out the average by adding up the list items and dividing by the size of the list    
    return avg

class_3B = {
    "marine": 18,
    "jean": 15,
    "coline": 8,
    "luc": 9,
}
class_3C = {
    "quentin": 17,
    "julie": 15,
    "marc": 8,
    "stephanie": 13,
}

print(f"Average for class 3B: {average(class_3B)}.")
print(f"Average for class 3C: {average(class_3C)}.")




