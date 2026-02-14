def rotations(a,n,a_size):
    for i in range(n):
        rotate(a,a_size)
def rotate(a,a_size):
    temp=a[0]
    for i in range(a_size-1):
        a[i]=a[i+1]
    a[a_size-1]=temp
def print1(a,a_size):
    for i in range(a_size):
        print(a[i], end=" ")
a=list(map(int,input().split()))
n=int(input())
a_size=len(a)
print1(a,a_size)
print()
rotations(a,n,a_size)
print1(a,a_size)
