import geometry
import sys

# 1. current folder
# 2. folders in PYTHONPATH
# 3. builtin folders

print(f"{geometry.PI = }")


circle = geometry.circle_area(8)
print(f"{circle = }")

rectangle = geometry.rectangle_area(10, 12)
print(f"{rectangle = }")

square = geometry.square_area(7.9)
print(f"{square = }")

geometry._helper()  # naughty!!
print('-' * 60)
print(f"{sys.prefix = }")
