

def doit(high_value, low_value):
    print(f"high_value: {high_value}    low_value: {low_value}")

doit(10, 3)
doit(100, 37)

hi_lo = 78, 4

doit(hi_lo[0], hi_lo[1])
doit(*hi_lo)
