import csv
import timeit
from custom_csv import CustomCsvReader

FILE = "test.csv"


def custom_csv_read():
    reader = CustomCsvReader(FILE)
    for _ in reader:
        pass


def python_csv_read():
    with open(FILE, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for _ in reader:
            pass


custom_time = timeit.timeit(custom_csv_read, number=3)
python_time = timeit.timeit(python_csv_read, number=3)

print("Custom CSV Reader Time:", custom_time)
print("Python CSV Reader Time:", python_time)
