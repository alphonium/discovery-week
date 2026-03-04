#!/usr/bin/env python3

from operator import itemgetter

def famous_births(db): # take a dictionary of dictionaries
    sorted_items = sorted(db.items(), key=itemgetter(1, "date_of_birth")) # sort the dictionary by birth dates
    
    for item, person in sorted_items: # display each entry chronologically forwards
        key = item[0] # not actually used here
        person = item[1]
        print(f"{person['name']} is a great scientist born in {person['date_of_birth']}")

women_scientists = {
    "ada": { "name": "Ada Lovelace", "date_of_birth": "1815"},
    "cecilia": { "name": "Cecilia Payne", "date_of_birth": "1900"},
    "lise": { "name": "Lise Meitner", "date_of_birth": "1878"},
    "grace": { "name": "Grace Hopper", "date_of_birth": "1906"},
}

famous_births(women_scientists)


# https://x.com/i/grok?conversation=2024443801222226047