
string_number = input("Enter a number as string: ")
print("Type:", type(string_number))

try:
    
    long_number = int(string_number)

    print("Conversion successful!")
    print("Converted number:", long_number)
    print("Type:", type(long_number))

except ValueError:

    print("Error: Invalid input! Please enter a numeric string.")