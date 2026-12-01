from pprint import pprint  # import prettyprint function

# global variables
COUNT = 42  
ANIMAL = 'Wombat'

def spam(fruit):  # function parameters are local
    knight = 'Lancelot'  # local variable

spam('mango')

# globals() returns dict of all globals
pprint(globals())
print()

g = globals()
g['COLOR'] = "blue"  # create a new variable
print("COLOR:", COLOR)

g['hello'] = lambda: print("hello")
hello()