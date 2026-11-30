def void(thing_being_decorated):
    return 42  # replace function with 42

name = "Guido"
x = void(name)  # decorate 'name', which is now 42, not a string
print(f"{x = } {type(x) = }")

@void  # decorate hello() function
def hello():
    print("Hello, world")

def howdy():
    print("Howdy, world")
howdy = void(howdy)  # also decorate howdy function

print(f"{hello = } {type(hello) = }")
print(f"{howdy = } {type(howdy) = }")
