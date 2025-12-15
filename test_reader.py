from custom_csv import CustomCsvReader

reader = CustomCsvReader("sample.csv")

for row in reader:
    print(row)
