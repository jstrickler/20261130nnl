import sys

city = "Durham"

print(city)
print(city, end=" ")
print("is nice")

a = "Austria"
b = "Belgium"
c = "Canada"

print(a, b, c)
print(a, b, c, sep="/")

print("your hair is on fire", file=sys.stderr)
print("important stuff!", flush=True)

with open('DATA/mary.txt') as mary_in:
    for raw_line in mary_in:
        line = raw_line.rstrip()  # strip spaces, \n, \r
        print(line)
print('-' * 60)

with open('DATA/mary.txt') as mary_in:
    mary_in.seek(22)
    print(f"{mary_in.tell() = }")
    
    contents = mary_in.read()
    print(contents)
print('-' * 60)

city = input("Specify a city: ")
print(f"{city = }")

