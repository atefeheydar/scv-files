"""
This script reads a CSV file, calculates total price for each product,
and writes the updated data to a new CSV file.
"""
# 1) --- Read a csv file ---
import csv

with open (r"D:\Downloads\New down\1741502118270796.csv", "r", encoding= "utf-8") as file:
    reader= csv.reader (file)
    next (reader) # skip the header
    data = []
    for row in reader:
        product = row[0]
        price = int (row[1])
        quantity = int (row [2])

        total = price * quantity
        row.append (total)
        data.append (row)

# 2) --- Write new cvs file ---
header = ["Product Name", "Price", "Quantity", "Total"]
with open ("products.csv", "w", newline= "", encoding= "utf-8") as file:
    writer = csv.writer (file)
    writer.writerow (header)
    writer.writerows (data)

print ("File create successfully!")

# 3) --- Read And Show new file ---
with open ("products.csv", "r", encoding= "utf-8") as file:
    reader = csv.reader (file)
    for row in reader:
        print (row)
