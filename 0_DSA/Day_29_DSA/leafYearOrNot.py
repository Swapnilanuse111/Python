year=int(input("Enter The Year"))
if year%400==0: 
    print(f"The Year {year} Is Leaf Year")
elif year%100==0:
    print(f"The Year {year} is Not Leaf Year")
elif year%4==0:
    print(f"The Year {year} is Leaf Year")
else:
    print(f"The Year {year} Is Not Leaf Year")