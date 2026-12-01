def trimmed(file_name):
    with open(file_name) as file_in:
        for line in file_in:
            yield line.rstrip('\n\r')  # 'yield' causes this function to return a generator object

mary_in = trimmed('../DATA/mary.txt')
for trimmed_line in mary_in:
    print(trimmed_line)


with  open('../DATA/mary.txt') as mary_in:
    for raw_line  in mary_in:
        print(raw_line.rstrip())

with open('../DATA/mary.txt') as mary_in:
    all_lines = (line.rstrip() for line in mary_in)
    # use lines here...