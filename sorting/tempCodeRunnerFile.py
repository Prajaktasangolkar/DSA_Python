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