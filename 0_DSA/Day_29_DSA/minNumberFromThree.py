numberOne=10
numberTwo=10
numberThree=10
if numberOne<numberTwo and numberOne<numberThree:
    print(f"The Number {numberOne} Is Smaller Than All Number")
elif numberTwo<numberOne and numberTwo<numberThree:
    print(f"The Number {numberTwo} Is Smaller Than All Number")
elif numberThree<numberOne and numberThree<numberTwo:
    print(f"The Number{numberThree} Is Smaller Than Other Number")
else:
    print("All Numbers Are Same")