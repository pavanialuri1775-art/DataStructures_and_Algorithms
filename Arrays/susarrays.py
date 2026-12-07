#1
arr=[2,3,4,5,6]
new_lst=[]
for i in range(len(arr)):#4
    ls=[]
    for j in range(i+1):#5
        ls.append(arr[j])
    new_lst.append(ls)
print(new_lst)

#2
def prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
n=int(input())
sum_total=0
mul_non_prime=1
for i in range(1,n+1):
    if prime(i):
        sum_total+=i
    else:
        mul_non_prime*=i
print(sum_total)
print(mul_non_prime)
        

        



        
        