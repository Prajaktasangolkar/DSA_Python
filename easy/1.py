#find largest
def largest(arr):
    maxi=greater=arr[0]
    for i in range(1,len(arr)):
        if(arr[i-1]<arr[i]):
            maxi=arr[i]
        greater=max(maxi,greater)
    return greater

arr=[1,32,56,2]
print(largest(arr))

#2nd largest
def largest(arr):
    maxi=arr[0]
    second=-1
    for i in range(1,len(arr)):
        if(arr[i]>maxi):
            second=maxi
            maxi=arr[i]
        elif arr[i]>second and arr[i]<maxi:
            second=arr[i]
    return second

arr=[1,32,56,2]
print(largest(arr))


#check order

def checkorder(arr):
    for i in range(1,len(arr)):
        if(arr[i-1]>arr[i]):
            return False
    return True

arr=[1,32,56,242]
print(checkorder(arr))

#remove repeated in order list
def checkorder(arr):
    a=[]
    a.append(arr[0])
    for i in range(1,len(arr)):
        if(arr[i-1]!=arr[i]):
            a.append(arr[i])
    return a

arr=[1,1,2,2,2,3,4,4,4]
print(checkorder(arr))

#move zero to end
def movezero(arr):
    temp=0
    left=0
    while left<len(arr):
        if arr[left]==0:
            left+=1
        else:
            arr[temp],arr[left]=arr[left],arr[temp]
            temp+=1
            left+=1
    return arr

arr=[1,0,4,0,0,0,9]
#arr=[0,0,3,2,1,5]
print(movezero(arr))

0,1,4,0,0,0,9

#fine unique number
def unique(arr):
    xor=0
    for i in range(len(arr)):
        xor=xor^arr[i]
    return xor
    
arr=[1,2,3,4,2,3,1]
print(unique(arr))


#Rearrange array such that even positioned are greater than odd
def rearrange(arr):
    for i in range(1,len(arr)):
        ind=i+1
        if (ind%2==0):
            if (arr[i-1]>arr[i]):
                arr[i-1],arr[i]=arr[i],arr[i-1]
        else:
            if(arr[i]>arr[i-1]):
                 arr[i-1],arr[i]=arr[i],arr[i-1]
    return arr
                
    
    
# arr=[1,2,2,1]
arr=[1,3,5]
print(rearrange(arr))

#Rearrange an array in maximum minimum form using Two Pointer Technique
def rearrange(arr):
    left=0
    right=len(arr)-1
    sub=[]
    while left<=right:
        if(left<=right):
            sub.append(arr[right])
            right-=1
        if(left<=right):
            sub.append(arr[left])
            left+=1
        
    return sub
                  
arr=[1, 2, 3, 4, 5, 6, 7]
print(rearrange(arr))

#Segregate Even and Odd numbers
def rearrange(arr):
    left=0
    right=len(arr)-1
    while left<right:
        if (arr[left]%2==0):
            left+=1
        if (arr[right]%2!=0):
            right-=1
        if left<right:
            arr[left],arr[right]=arr[right],arr[left]
            left+=1
            right-=1
    return arr
    
                  
arr=[1, 12, 23]
print(rearrange(arr))

# Reversal algorithm for Array rotation
def rotate_left(arr,start,end):
    while start<end:
        arr[start],arr[end]=arr[end],arr[start]
        start+=1
        end-=1
    return arr
def rotate(arr,d):
   n=len(arr)
   d=d%n
   rotate_left(arr,0,d-1)
   rotate_left(arr,d,n-1)
   rotate_left(arr,0,n-1)
   return arr
       
                  
arr=[1, 2, 3, 4, 5, 6, 7]
d=2
print(rotate(arr,d))


#Sort an array in wave form
def rearrange(arr):
    for i in range(1,len(arr)):
        ind=i+1
        print(i,"i+1",i+1)
        if(ind%2==0):
            if(arr[i-1]<arr[i]):
                arr[i-1],arr[i]=arr[i],arr[i-1]
        else:
            if(arr[i-1]>arr[i]):
                arr[i-1],arr[i]=arr[i],arr[i-1] 
    return arr 
     
#arr=[1, 2, 3, 4, 5]
arr=[2, 4, 7, 8, 9, 10]
print(rearrange(arr))

#this is wrong 
def rearrange(arr):
    for i in range(0,len(arr)-1,2):
       arr[i],arr[i+1],arr[i+1],arr[i]
    return arr 
     
#arr=[1, 2, 3, 4, 5]
arr=[2, 4, 7, 8, 9, 10]
print(rearrange(arr))

#Count Possible Triangles

def triangle(arr):
    n=len(arr)
    count=0
    arr.sort()
    for k in range(n-1,1,-1):
        #1: This is the stop condition. We stop before index 1 because we need at least two other numbers before $k$ to form a triangle (indices 0 and 1).
        i=0
        j=k-1
        while (i<j):
            if (arr[i]+arr[j]>arr[k]):
                count+=(j-i) #Check: Is $arr[i] + arr[j] > arr[k]$? $\rightarrow$ $3 + 6 > 7$? Yes (9 > 7).
                j-=1
            else:
                i+=1
    return count
                
     
#arr=[1, 2, 3, 4, 5]
arr=[10, 21, 22, 100, 101, 200, 300]
print(triangle(arr))


#Find all distinct elements in a given array
def triangle(arr):
    n=len(arr)
    s=[]
    for i in range(0,len(arr)):
        if(arr[i] not in s):
          s.append(arr[i])
    return s
        
#arr=[1, 2, 3, 4, 5]
arr=[2, 2, 3, 3, 7, 5]
print(triangle(arr))
##or
def triangle(arr):
    s=set(arr)
    return list(s)
        
#arr=[1, 2, 3, 4, 5]
arr=[2, 2, 3, 3, 7, 5]
print(triangle(arr))

#ladder
def ladder(arr):
    a=[]
    a.append(arr[len(arr)-1])
    for i in range(len(arr)-2,0,-1):
        if(a[len(a)-1]<=arr[i]):
            a.append(arr[i])
    return a[::-1]
        
#arr=[16, 17, 4, 3, 5, 2]
arr=[1, 2, 3, 4, 5, 2]
print(ladder(arr))

#Subarray with Given Sum
def subarray(arr,target):
    left=0
    sum=0
    for i in range(0,len(arr)):
        sum+=arr[i]
        while sum > target and left < i: #your code does work because the sum never exceeds the target so drastically that you need to remove more than one element at a time.
            #if condition only remove 1 left while remove all which are greater than target
            sum -= arr[left]
            left += 1
        # if(sum>target):

        #     sum-=arr[left]

        #     left+=1
        if (sum==target):
            return [left + 1, i + 1]
    return [-1]
            
            
#arr=[15, 2, 4, 8, 9, 5, 10, 23] 
arr=[1, 10, 50, 2] 
target=2
print(subarray(arr,target))

#missing number
def missing(arr):
    sums=sum(arr)
    N=len(arr)
    s1=(N*(N+1))//2
    return s1-sums
    
arr=[3,0,1]
print(missing(arr))

# Maximum Consecutive One’s in the array
def subarray(arr):
    count=0
    for i in range(0,len(arr)):
        if(arr[i]==1):
            count+=1
        if(arr[i]!=1):
            count=0
    
    return count
            
            

arr=[1, 1, 0, 1, 1, 1] 
print(subarray(arr,))

#  Longest Subarray with given Sum K(Positives)
def subarray(arr,k):
    left=0
    s=0
    max_length=0
    for i in range(0,len(arr)):
        s+=arr[i]
        print(s)
        while s>k and left<i:
            s-=arr[left]
            left+=1
        if s==k:
             current_window_len=i-left+1
             max_length = max(max_length, current_window_len)
    return max_length
            
            
arr=[2,3,5,1,9]
k=10
print(subarray(arr,k))


#union of 2 sorted array 
def union(a1,a2):
    i=0
    j=0
    n=len(a1)
    m=len(a2)
    s=[]
    while i<n and j<m:
        if a1[i]<=a2[j]:
            s.append(a1[i])
            i+=1          
        else:
            s.append(a2[j])
            j+=1

    while i<n :
        if s[-1]!=a1[i]:
         s.append(a1[i])
        i+=1
    while j<m :
        if s[-1]!=a2[j]:
         s.append(a2[j])
        j+=1
    return s
    
a1 = [1, 2, 3, 4, 5] 
a2 = [2, 3, 4, 4, 5] 
print(union(a1,a2))



#union of 2 sorted array 
def union(a1,a2):
    i=0
    j=0
    n=len(a1)
    m=len(a2)
    s=[]
    while i<n and j<m:
        if a1[i]<a2[j]:
            if(len(s)==0 or s[-1]!=a1[i]):
              s.append(a1[i])
            i+=1          
        else:
            if (len(s)==0 or s[-1]!=a2[j]):  
             s.append(a2[j])
            j+=1

    while i<n :
        if s[-1]!=a1[i]:
         s.append(a1[i])
        i+=1
    while j<m :
        if s[-1]!=a2[j]:
         s.append(a2[j])
        j+=1
    return s
    
a1 = [1, 2, 3, 4, 5] 
a2 = [2, 3, 4, 4, 5] 
print(union(a1,a2))


#find interaction
def interaction(a1,a2,n,m):
    i=0
    j=0
    s=[]
    while i<n and j<m:
        if (a1[i]<a2[j]):
            i+=1
        elif a1[i]>a2[j]:
            j+=1
        else:
            s.append(a1[i])
            i+=1
            j+=1
    return s
    
n = 10
m = 7
a1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
a2 = [2, 3, 4, 4, 5, 11, 12]
print(interaction(a1,a2,n,m))
