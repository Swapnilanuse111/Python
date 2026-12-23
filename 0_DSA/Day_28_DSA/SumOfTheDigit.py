num=int(input("Enter The Number"))
sum=0
for i in num:
    digit=num%10
    sum=sum+digit
    num=num//10
print(sum)