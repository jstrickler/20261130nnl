from struct import Struct

puzzle_layout = 'fififhHfIdfdIiIh'
layout = Struct(puzzle_layout)

with open('../DATA/puzzle.data', 'rb') as puzzle_in:
    puzzle_data = puzzle_in.read()

    values = layout.unpack(puzzle_data)

    raw_bytes = [int(v) for v in  values]

    name_letters = [chr(b) for b in raw_bytes]

    print(''.join(name_letters))

    print(f"{bytes(raw_bytes).decode() = }")
    



# one-liner version -- just don't do this in production!!
print(''.join([chr(int(v)) for v in layout.unpack(open('../DATA/puzzle.data', 'rb').read())]))
