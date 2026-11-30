name = "Fred"
value = 38.3802

print(f"My name is {name}")

name = "Mary"

values = [1, 2, 3]
wombat = values

wombat.append(99)

print(f"{values = }")


meercat = list(values)

meercat.append("python is fun")

print(f"{values = }")


print(f"{len(values) = }")

airports = {
   'EWR': 'Newark',
   'YYZ': 'Toronto',
   'SJU': 'San Juan',
   'MCI': 'Kansas City',
   'SFO': 'San Francisco',
   'RDU': 'Raleigh-Durham',
   'LTN': 'London',  # (Luton)
   'LGW': 'London',  # (Gatwick)
   'LHR': 'London',  # (Heathrow)
   'SJC': 'San Jose',
   'MCO': 'Orlando',
   'YCC': 'Calgary',
   'ABQ': 'Albuquerque',
   'OAK': 'Oakland',
   'SMF': 'Sacramento',
   'YOW': 'Ottawa',
   'IAD': 'Dulles',
}
print(f"{airports['YCC'] = }")
print(f"{airports.get('YCC', 'NOT FOUND') = }")
print(f"{airports.get('UVX', 'NOT FOUND') = }")


