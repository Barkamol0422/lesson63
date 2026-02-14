def reverse(a,a_size,n):
    temp=0
    while temp<a_size:
        end=min(temp+n-1, a_size-1)
        start=temp
        while end>start:
            a[start], a[end]=a[end], a[start]
            end-=1
            start+=1
        temp+=n
a=list(map(int,input("Enter an array: ").split(",")))
a_size=len(a)
n=int(input("Enter a size of a group: "))
reverse(a,a_size,n)
for i in range(a_size):
    print(a[i],end=" ")
