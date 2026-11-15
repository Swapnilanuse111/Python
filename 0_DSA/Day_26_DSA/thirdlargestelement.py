nums=[1,2,3]
largest=float('-inf')
s_largest=float('-inf')
t_largest=float('-inf')
for i in nums:
    if i>largest:
        t_largest=s_largest
        s_largest=largest
        largest=i
    elif i>s_largest and largest!=i:
        t_largest=s_largest
        s_largest=i
    elif i>t_largest and s_largest!=i and largest!=i:
        t_largest=i
    if t_largest==float('-inf'):
        print(t_largest)
        # return largest
        print(largest)
    
