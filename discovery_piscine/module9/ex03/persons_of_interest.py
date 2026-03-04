#!/usr/bin/env python3

def get_birth_year(item): # Helper function that tells sorted() which value to use for ordering
    return item[1]["date_of_birth"] # extract birth year from the inner dictionary


def famous_births(db):
    sorted_items = sorted(db.items(), key=get_birth_year) # Sort dictionary items by birth year using our helper function
    # Loop through sorted list and print each scientist
    for _, person in sorted_items: # _ means ignore the dictionary key
        print(f"{person['name']} is a great scientist born in {person['date_of_birth']}")




women_scientists = {
    "ada": { "name": "Ada Lovelace", "date_of_birth": "1815"},
    "cecilia": { "name": "Cecilia Payne", "date_of_birth": "1900"},
    "lise": { "name": "Lise Meitner", "date_of_birth": "1878"},
    "grace": { "name": "Grace Hopper", "date_of_birth": "1906"},
}

famous_births(women_scientists)



""" SHORTER VERSION OF SAME LOGIC BUT USING A LAMBDA FUNCTION (wasn't 100% comfortable explaining a lambda function)

def famous_births(db):
    sorted_items = sorted(db.items(), key=lambda item: item[1]["date_of_birth"])
    for _, person in sorted_items:
        print(f"{person['name']} is a great scientist born in {person['date_of_birth']}") 
"""
