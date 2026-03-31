#selection sort
def selectionsort(arr):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]>arr[j]:
                arr[i],arr[j]=arr[j],arr[i]
    return arr
            
arr=[23,14,56,78,12]
print(selectionsort(arr))

#Bubble sort
def bubblesort(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-1):
            if arr[j]>arr[j+1]:
                arr[j+1],arr[j]=arr[j],arr[j+1]
    return arr
            
arr=[23,14,56,78,12]
print(bubblesort(arr))

#insertion sort
def insertionsort(arr):
    for i in range(1,len(arr)):
        temp=arr[i]
        j=i-1
        while j>=0 and arr[j]>temp:
            arr[j+1]=arr[j]
            j=j-1
        arr[j+1]=temp  
    return arr
            
arr=[23,14,56,78,12]
print(insertionsort(arr))


#merge 2 sorted array
def mergesort(a1,a2):
   a3=[]
   i,j=0,0
   m=len(a1)
   n=len(a2)
   while i<m and j<n:
        if a1[i]<a2[j]:
           a3.append(a1[i])
           i+=1
        else:
            a3.append(a2[j])
            j+=1
   while i<m :
       a3.append(a1[i])
       i+=1
   while j<n:
       a3.append(a2[j])
       j+=1
   return a3
       
    
a1 = [1,2,3,4,5] 
a2 = [2,3,4,4,5]   
    
# a1=[1,3,5,7]
# a2=[0,2,6,8,9]
mergesort(a1,a2)


#binary search
def binarysearch(arr,x):
    l=0
    u=len(arr)-1
    for i in range(len(arr)):
        m=(l+u)//2
        if x==arr[m]:
            return True
        elif x>arr[m]:
            u=m-1
        else:
            l=m+1
    return False
    
    
arr=[23,14,56,78,12]
x=56
print(binarysearch(arr,x))