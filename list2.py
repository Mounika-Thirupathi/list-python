# 1.# Flatten a nested list (one level deep)
def fun(l):
    res = []
    for i in l:
        for j in i:
            res.append(j)
    return res
l = [[1,2,3],[4,5],[6]]
print(fun(l))

# 2.Get common elements from two lists.
def fun(l1,l2):
    res=[]
    for i in l1:
        for j in l2:
            if i==j:
                res.append(i)
    return res
l1=list(map(int,input("enter a list1:").split()))
l2=list(map(int,input("enter a list2:").split()))
print(fun(l1,l2))

# 3.Get elements only in the first list
def fun(l1,l2):
    res=[]
    for i in l1:
        if i not in l2:
            res.append(i)
    return res
l1=list(map(int,input("enter a list1:").split()))
l2=list(map(int,input("enter a list2:").split()))
print(fun(l1,l2))

# 4.Merge and remove duplicates from two lists.
def fun(l1,l2):
    res=l1+l2
    s=[]
    for i in res:
        if i not in s:
            s.append(i)
    return s
l1=list(map(int,input("enter a list1:").split()))
l2=list(map(int,input("enter a  list2:").split()))
print(fun(l1,l2))
            
# 5.Group list items into sublists of size 2.
def fun(l1):
    res=[]
    for i in range(0,len(l1),2):
        res.append(l1[i:i+2])
    return res
l1=list(map(int,input("enter a list:").split()))
print(fun(l1))

# 6.Find second largest element.
def fun(l):
    f=s=float('-inf')
    for i in l:
        if i>f:
            s=f
            f=i
        elif i>s and i!=f:
            s=i
    if s!=float('inf'):
        return s
    else:
        return None
l=list(map(int,input("enter a list:").split()))
print(fun(l))

# 7.Find third smallest element.
def fun(l):
    f=s=t=float('inf')
    for i in l:
        if i<f:
            t,s,f=s,f,i
        elif i<s and i!=f:
            t,s=s,i
        elif i<t and i!=s and i!=f:
            t=i
    if t!=float('inf'):
        return t
    else:
        return None
l=list(map(int,input("enter a list:").split()))
print(fun(l))

# 8.Rotate list to the right by 2.
def fun(l,k):
    return l[-k:]+l[:-k]
l=list(map(int,input("enter a list:").split()))
k=int(input("enter a number:"))
print(fun(l,k))

# 9.Rotate list to the left by 3.
def fun(l,k):
    return l[k:]+l[:k]
l=list(map(int,input("enter a list:").split()))
k=int(input("enter a number:"))
print(fun(l,k))

# 10.Check if two lists are equal.
def fun(l1,l2):
    for i in l1:
        for j in l2:
            if i==j:
                return "yes"
            else:
                return "no"
l1=list(map(int,input("enter a list:").split()))
l2=list(map(int,input("enter a list:").split()))
print(fun(l1,l2))

# 11.Find all indices of a given value.
def fun(l,n):
    seen=[]
    for i in range(len(l)):
        if l[i]==n:
            seen.append(i)
    return seen 
l=list(map(int,input("enter a list:").split()))
n=int(input("enter a value:"))
print(fun(l,n)) 

# 12.Check if list is palindrome.
def fun(l):
    if l==l[::-1]:
        return "true"
    else:
        return "false"
l=list(map(int,input("enter a list:").split()))
print(fun(l))

# 13.Generate a list of squares up to n.
def fun(n):
    s=[]
    for i in range(1,n+1):
        s.append(i*i)
    return s
n=int(input("enter a number:"))
print(fun(n))

# 14.Convert list of integers to list of strings.
def fun(l):
    s=[]
    for i in l:
        s.append(str(i))
    return s
l=list(map(int,input("enter a list:").split()))
print(fun(l))

# 15.Convert list of strings to integers
def fun(l):
    s=[]
    for i in l:
        s.append(int(i))
    return s
l=list(map(str,input("enter a string:").split()))
print(fun(l))

# 16.Count positive and negative numbers.
def fun(l):
    s1=0
    s2=0
    for i in l:
        if i>0:
            s1+=1
        else:
            s2+=1
    return s1,s2
l=list(map(int,input("enter a list:").split()))
print(fun(l))

# 17.Pair each item with its index.
def fun(l):
    d={}
    for i in range(len(l)):
        d[l[i]]=i
    return d
l=list(map(int,input("enter a list:").split()))
print(fun(l))        

# 18.Split a list in half.
def fun(l):
    s=[]
    s1=[]
    mid=(len(l))//2
    s=l[:mid]
    s1=l[mid:]
    return s,s1
l=list(map(int,input("enter a list:").split()))
print(fun(l))        

# 19.Convert 2D list to 1D list.
def fun(l):
    s=[]
    for i in l:
        for j in i:
            s.append(j)
    return s
l=[[1,2],[3,4],[5,6],[7,8]]
print(fun(l))

# 20.Filter names starting with "A".
def fun(l):
    s = []
    for i in l:
        if i.startswith("A"):
            s.append(i)
    return s
l = input("Enter names separated by space: ").split()
print(fun(l))
