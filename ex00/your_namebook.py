#!/usr/bin/env python3

def array_of_names(persons: dict):
    names = []

    for name in persons:
        value = persons[name]
        fullname=name.capitalize() + " " + value.capitalize()
        names.append(fullname)

    return names
        

persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}
print(array_of_names(persons))