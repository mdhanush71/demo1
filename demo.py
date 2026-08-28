print("Hello World")

#largest element array
a=[10,20,60,30,40,50]
large=0
for i in a:
    if i>large:
        large=i
print(large)


# second largest element in array
a=[10,20,60,30,40,50]
large=0
second=0
for i in a:
    if i>large:
        large=i
print(large)
for i in a:
    if i>second and i!=large:
        second=i
print(second)



# remove the duplicate element in array
a=[10,20,60,30,30,40,40,50]
b=[]
for i in a:
    if i not in b:
        b.append(i)
print(b)

#array is sorted
a = [1, 2, 3, 4, 5]
b=sorted(a)
if b==a:
    print("array is sorted")
else:
    print("not sorted")


#sum of all element in array
a=[1,2,4,5,6]
b=0
for i in a:
    b=b+i
print(b)

#count even and odd numbers
a=[1,2,4,5,6]
b=0
c=0
for i in a:
    if i%2==0:
        b=b+1
    else:
        c=c+1
print(b)
print(c)


#reverse a array
a=[1,2,4,5,6]
n=len(a)
for i in range(n+1):
    for j in range(n-i-1):
        if a[j]<a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print(a)


#check array is sorted
a=[1,2,8,5,6]
b=sorted(a)
print(b)
if b==a:
    print("sorted")
else:
    print("not sorted")



#Count positive, negative and zero
a=[0,0,3,2,1,3,-9,-9,-4,-2,5,-3,-3,58,-98,0]
positive=0
negative=0
zero=0
for i in a:
    if i>0:
        positive+=1
    elif i<0:
        negative+=1
    else:
        zero+=1
print("positive",positive)
print("negative",negative)
print("zero",zero)


#count frequently number
a=[0,0,3,2,1,3,-9,-9,-4,-2,5,-3,-3,58,-98,0]
b={}
for i in a:
    b[i]=b.get(i,0)+1
print(b)


#Find the second smallest element
a=[1,2,3,4,5,5,6,63]
small=float('inf')
second_small=float('inf')
for i in a:
    if i<small:
        small=i
    elif i<second_small and i!=small:
        second_small=i
print(small)
print(second_small)


#all zero's at right 
a=[1,3,0,9,8,0,9,7,4]
n=len(a)
for i in range(n-1):
    for j in range(n-i-1):
        if a[j]==0:
            a[j],a[j+1]=a[j+1],a[j]
print(a)

#all zero's at left
a=[1,3,0,9,8,0,9,7,4]
n=len(a)
for i in range(1,n-1):
    for j in range(1,n-i-1):
        if a[j]==0:
            a[j],a[j-1]=a[j-1],a[j]
print(a)
