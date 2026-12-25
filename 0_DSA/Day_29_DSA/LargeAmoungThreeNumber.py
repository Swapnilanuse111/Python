numberOne = int(input("Enter The First Number: "))
numberTwo = int(input("Enter The Second Number: "))
numberThree = int(input("Enter The Third Number: "))

if numberOne >= numberTwo and numberOne >= numberThree:
    print(f"The Largest Number Is: {numberOne}")

elif numberTwo >= numberOne and numberTwo >= numberThree:
    print(f"The Largest Number Is: {numberTwo}")

else:
    print(f"The Largest Number Is: {numberThree}")