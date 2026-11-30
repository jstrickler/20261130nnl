
PRESIDENT_DATA_FILE_PATH = "../DATA/presidents.txt"

presidents = []

with open(PRESIDENT_DATA_FILE_PATH) as presidents_in:
    for raw_line in presidents_in:
        term, last_name, first_name, birthdate, *_ = raw_line.split(':')
        raw_year, raw_month, raw_day = birthdate.split('-')
        president_data = last_name, int(raw_year), int(raw_month), int(raw_day)
        presidents.append(president_data)

# each element of presidents is a tuple in this format: ('Washington', 1732, 2, 22)
