x = 10
if x<0:
    print("False")
if x!=0 and x % 10==0:
    print("False")

reversed_num=0
while x>reversed_num:
    digit=x%10
    reversed_num=digit+reversed_num*10
    x=x//10
print(x==reversed or x==reversed_num//10)


