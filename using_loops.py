nums = [800, 80, 1000, 32, -3, 8,18, 255, 400, 5, 5000]

for n in nums:
    print(n / 37)
print('-' * 60)

for n in nums:
    if n > 5000:
        print("BIG NUMBER")
        break
else:
    print("big number not found")


while True:
    name = input("Enter name (q to quit): ")
    if name == 'q':
        break
    print(f"{name = }")
