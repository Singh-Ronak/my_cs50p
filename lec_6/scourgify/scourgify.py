import csv
import sys

def main():
    if check_args(sys.argv):
        before = sys.argv[1]
        after  = sys.argv[2]
    check_type(before)
    f_before = check_file(before)
    make_file(f_before, after)

def check_args(args):
    if len(args) > 3: sys.exit("Too many command-line arguments")
    elif len(args) < 3: sys.exit("Too few command-line arguments")
    return True

def check_type(filename):
    if filename.endswith(".csv"): return
    else: sys.exit("Not a CSV file")

def check_file(filename):
    try:
        file = open(filename)
        return file
    except FileNotFoundError:
        sys.exit(f"Could not read {filename}")

def make_file(f_before, after):
    rows = data_as_list_of_dict_rows(f_before)
    new_rows = name_to_first_last(rows)
    with open(after, "w") as file:
        writer = csv.DictWriter(file, fieldnames=["first","last","house"])
        writer.writeheader()
        for row in new_rows:
            writer.writerow(row)
    file.close()


def data_as_list_of_dict_rows(f):
    rows = []
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)
    f.close()
    return rows

def name_to_first_last(rows):
    students = []
    for stu in rows:
        last, first = stu["name"].split(", ")
        students.append({"first":first, "last":last, "house":stu["house"]})
    return students

if __name__ == "__main__":
    main()
