#!/usr/bin/env python3

def find_the_redheads(family: dict):
    redheads = list(filter(lambda name: family[name] == "red", family.keys()))
    return redheads
#def check_color(name):return family[name] == "red" #lambda altern that

dupont_family = {
    "florian": "red",  # key:value
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))