from tabulate import tabulate
import sys
import csv

def main():
    if check_arg(sys.argv): filename = sys.argv[1]
    check_type(filename)
    f = check_file(filename)
    rows = file_data_as_rows(f)
    print(table(rows))

def check_arg(args):
    if len(args) > 2: sys.exit("Too many command-line arguments")
    elif len(args) < 2: sys.exit("Too few command-line arguments")
    else: return True

def check_type(filename):
    if filename.endswith(".csv"): return
    else: sys.exit("Not a CSV file")

def check_file(filename):
    try:
        file = open(filename)
        return file
    except FileNotFoundError:
        sys.exit("File does not exist")

def file_data_as_rows(file):
    rows = []
    reader = csv.reader(file)
    for row in reader:
        rows.append(row)
    return rows

def table(rows):
    return tabulate(rows, headers="firstrow", tablefmt="grid")


if __name__ == "__main__":
    main()
