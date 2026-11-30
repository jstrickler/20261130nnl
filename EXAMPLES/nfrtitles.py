import csv

def get_nfr_title_list():
    with open('../DATA/nfr.csv') as nfr_in:
        rdr = csv.reader(nfr_in)
        return list(row[0] for row in rdr)

if __name__ == "__main__":
    print(get_nfr_title_list())
