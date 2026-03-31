#find largest
def largest(arr):
   maxi=arr[0]
   for i in range(1,len(arr)):
       if arr[i]>maxi:
           maxi=arr[i]
   return maxi
arr=[1,32,56,2]
print(largest(arr))

#2nd largest
def largest(arr):
   maxi=arr[0]
   sec=-1
   for i in range(1,len(arr)):
       if arr[i]>maxi:
           sec=maxi
           maxi=arr[i]
       elif sec<arr[i] and maxi>arr[i]:
           sec=arr[i]
   return sec  

arr=[1,32,56,2]
print(largest(arr))


#check order

def checkorder(arr):
    

arr=[1,32,56,242]
print(checkorder(arr))

#remove repeated in order list
def checkorder(arr):
   s=[]
   for i in range(len(arr)):
       if arr[i] not in s :
           s.append(arr[i])
   return s

arr=[1,1,2,2,2,3,4,4,4]
print(checkorder(arr))

def checkorder(arr):
   s=list(set(arr))
   return s

arr=[1,1,2,2,2,3,4,4,4]
print(checkorder(arr))

#move zero to end
def movezero(arr):
    left=0
    temp=0
    n=len(arr)-1
    for i in range(len(arr)):
        if arr[i]==0:
            left+=1
        else:
            arr[i],arr[temp]=arr[temp],arr[i]
            left+=1
            temp+=1
    return arr
    
arr=[1,0,4,0,0,0,9]
#arr=[0,0,3,2,1,5]
print(movezero(arr))

0,1,4,0,0,0,9

#fine unique number
def unique(arr):
    xor=0
    for i in arr:
        xor=xor^i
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
                if (arr[i]>arr[i-1]):
                    arr[i],arr[i-1]=arr[i-1],arr[i]
    return arr
# arr=[1,2,2,1]
arr=[1,3,5]
print(rearrange(arr))

#Rearrange an array in maximum minimum form using Two Pointer Technique
def rearrange(arr):
    left=0
    right=len(arr)-1
    s=[]
    while left<=right:
        if left<=right:
            s.append(arr[right])
            right-=1
        if left<=right:
            s.append(arr[left])
            left+=1
    return s
             
arr=[1, 2, 3, 4, 5, 6, 7]
print(rearrange(arr))

#Segregate Even and Odd numbers
def rearrange(arr):
     left=0
     right=len(arr)-1
     while left<right:
         if arr[left]%2==0:
             left+=1
         if arr[right]%2!=0:
             right-=1
         if left<right:
             arr[left],arr[right]=arr[right],arr[left]
             left+=1
             right-=1
     return arr
arr=[1, 12, 23]
print(rearrange(arr))

# Reversal algorithm for Array rotation
def rotateleft(start,end,arr):
    while start<end:
        arr[start],arr[end]=arr[end],arr[start]
        start+=1
        end-=1
    return arr
def rotate(arr,d):
    n=len(arr)
    rotateleft(0,d-1,arr)
    rotateleft(d,n-1,arr)
    rotateleft(0,n-1,arr)
    return arr
    
                  
arr=[1, 2, 3, 4, 5, 6, 7]
d=2
print(rotate(arr,d))


#Sort an array in wave form
def rearrange(arr):
    
     
#arr=[1, 2, 3, 4, 5]
arr=[2, 4, 7, 8, 9, 10]
print(rearrange(arr))

#this is wrong 
def rearrange(arr):
   
     
#arr=[1, 2, 3, 4, 5]
arr=[2, 4, 7, 8, 9, 10]
print(rearrange(arr))

#Count Possible Triangles

def triangle(arr):
    
                
     
#arr=[1, 2, 3, 4, 5]
arr=[10, 21, 22, 100, 101, 200, 300]
print(triangle(arr))


#Find all distinct elements in a given array
def triangle(arr):
    
        
#arr=[1, 2, 3, 4, 5]
arr=[2, 2, 3, 3, 7, 5]
print(triangle(arr))
##or
def triangle(arr):
    
        
#arr=[1, 2, 3, 4, 5]
arr=[2, 2, 3, 3, 7, 5]
print(triangle(arr))

#ladder
def ladder(arr):
    
#arr=[16, 17, 4, 3, 5, 2]
arr=[1, 2, 3, 4, 5, 2]
print(ladder(arr))

#Subarray with Given Sum
def subarray(arr,target):
   
            
#arr=[15, 2, 4, 8, 9, 5, 10, 23] 
arr=[1, 10, 50, 2] 
target=2
print(subarray(arr,target))

#missing number
def missing(arr):
    
    
arr=[3,0,1]
print(missing(arr))

# Maximum Consecutive One’s in the array
def subarray(arr):
    
arr=[1, 1, 0, 1, 1, 1] 
print(subarray(arr,))

#  Longest Subarray with given Sum K(Positives)
def subarray(arr,k):
   
            
arr=[2,3,5,1,9]
k=10
print(subarray(arr,k))


#union of 2 sorted array 
def union(a1,a2):
    
    
a1 = [1, 2, 3, 4, 5] 
a2 = [2, 3, 4, 4, 5] 
print(union(a1,a2))



#union of 2 sorted array 
def union(a1,a2):
    
    
a1 = [1, 2, 3, 4, 5] 
a2 = [2, 3, 4, 4, 5] 
print(union(a1,a2))


#find interaction
def interaction(a1,a2,n,m):
    
    
n = 10
m = 7
a1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
a2 = [2, 3, 4, 4, 5, 11, 12]
print(interaction(a1,a2,n,m))
