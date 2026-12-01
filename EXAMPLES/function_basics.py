# define function
def say_hello():
    print("Hello, world")

x = say_hello()  # Call function
print(f"{x = }")


def greet(whom="world"):  # positional parameters
    print(f"Hello, {whom}")

greet("world")
greet("New York")
greet(whom="Mom")
greet()


def average(*nums):
    return sum(nums) / len(nums)

print(f"{average(17, 8, 99, -4) = }")

big_list = list(range(1_000_000))
print(f"{average(*big_list) = }")

#                required  optional  special
def find_pattern(pattern, *files, ignore_case=False):
    print(pattern, files, ignore_case)

find_pattern("wombat", 'animals.txt', 'australia.txt', ignore_case=True)


valid_keys = {'filename', 'max_search_depth', 'favorite_color'}


def my_app_config(**config_values):
    for key, value in config_values.items():
        if key in valid_keys:
            # set key and value
            pass
        else:
            raise ValueError("Invalid configuration key")

my_app_config(filename="foo.txt", favorite_color="red")
my_app_config(max_search_depth=3)
# my_app_config(timeout=5)

import lxml.etree as et

node = et.Element('country', capital="Ottawa")
node.text = "Canada"
print(et.tostring(node, pretty_print=True).decode())


def generic(*args, **kwargs):
    pass


