from collections import defaultdict

#Rearrange array to make arr[i] = i
def rearrange(arr):
    for i in range(len(arr)):
        while arr[i]!=-1 and arr[i]!=i:
            trans_new=arr[i]
            arr[i],arr[trans_new]=arr[trans_new],arr[i]
    return arr
    
arr=[-1, -1, 6, 1, 9, 3, 2, -1, 4, -1]
print(rearrange(arr))
#or
def rearrange(arr):
    i=0
    while i<len(arr):
        if arr[i]!=-1 and arr[i]!=i:
            trans_new=arr[i]
            arr[i],arr[trans_new]=arr[trans_new],arr[i]
        else:
            i=i+1
    return arr
    
arr=[-1, -1, 6, 1, 9, 3, 2, -1, 4, -1]
print(rearrange(arr))

# 3.Rearrange positive and negative numbers in O(n) time and O(1) extra space
def rearrange(arr):
    j=-1
    for i in range(len(arr)):
        if arr[i]<0:
            j+=1
            arr[i],arr[j]=arr[j],arr[i]
    #Then we will get i=2 as [-1, -3, -7, 4, 5, 6, 2, 8, 9]
    pos=j+1
    neg=0
    while pos<len(arr) and neg <pos and arr[neg]<0:
        print(arr[neg],arr[pos])
        arr[neg],arr[pos]=arr[pos],arr[neg]
        pos+=1
        neg+=2
    return arr
        
            
    
arr=[-1, 2, -3, 4, 5, 6, -7, 8, 9]
print(rearrange(arr))

#0r equal number of positive and negative numbers.
def rearrange(arr):
        ans=[0]*len(arr)
        neg=1
        pos=0
        for num in arr:
            if num>0:
                ans[pos]=num
                pos+=2
            else:
                ans[neg]=num
                neg+=2
        return ans
arr=[3,1,-2,-5,2,-4]
print(rearrange(arr))

#Reorder an array according to given indexes

def rearrange(arr,index):
    
    for i in range(len(arr)):
        while index[i]!=i:
            t=index[i]
            arr[i],arr[t]=arr[t],arr[i]
            index[i],index[t]=index[t],index[i]
    return arr
    
arr=[50, 40, 70, 60, 90]
index=[3,  0,  4,  1,  2]
print(rearrange(arr,index))

#Search in a Sorted and Rotated Array
#(binary serach u can use here for O(log n))
def rearrange(arr,key):
    
    for i in range(len(arr)):
        if (arr[i]==key):
            return i
    return [-1]
    
arr=[5, 6, 7, 8, 9, 10, 1, 2, 3]
key=3
print(rearrange(arr,key))


#Rotation Count in a Rotated Sorted array
def rotate(arr):
    mindex=0
    min=arr[0]
    for i in range(1,len(arr)):
        if(min>arr[i]):
            min=arr[i]
            mindex=i
            
    return mindex
                
    
arr=[15, 18, 2, 3, 6, 12]
print(rotate(arr))
#or Binary Search on a Rotated Sorted Array
def rotate(arr):
    low=0
    high=len(arr)-1
    while low<=high:
        if arr[low]<=arr[high]:
            return low
        
        mid=(low+high)//2
        
        if arr[mid]>arr[high]:
            low=mid+1
        else:
            high =mid
    return low 
  
arr=[15, 18, 2, 3, 6, 12]
print(rotate(arr))

#Two Sum : Check if a pair with given sum exists in Array
 
def twoSum(arr,target):
     for i in range(len(arr)):
         for j in range(i+1,len(arr)):
             if arr[i]+arr[j]==target:
                 return True
     return False
 
arr=[2,6,5,8,11]
target=14
print(twoSum(arr,target))
 
#or
def twoSum(arr,target):
     seen=set(arr)
     for num in arr:
         temp=target-num
         if temp in seen:
             return 'YES'
     return 'NO'
 
arr=[2,6,5,8,11]
target=14
print(twoSum(arr,target))
#or
def twoSum(arr,target):
     prevMap={}
     for i in range(len(arr)):
         n=arr[i]
         diff=target-arr[i]
 
         if diff in prevMap:
             return  [prevMap[diff], i]
         prevMap[n]=i
     return [-1 -1 ]
   
 
arr=[2,6,5,8,11]
target=14
print(twoSum(arr,target))
 
 
#Sort an array of 0s, 1s and 2s
def sorting(arr):
    left=0
    right=len(arr)-1
    mid=0
    while mid<=right:
        if arr[mid]==0:
            arr[left],arr[mid]=arr[mid],arr[left]
            left+=1
            mid+=1
        elif arr[right]==1:
           mid+=1
        else:
            arr[mid],arr[right]=arr[right],arr[mid]
            right-=1
    return arr
 
       
arr=[1, 0, 2, 1, 0]
print(sorting(arr))
 
#Find the Majority Element that occurs more than N/2 times
def majority(arr):
    new={}
    for i in range(len(arr)):
        n=arr[i]
        if arr[i] not in new:
           new[n]=1
        else:
            new[n]+=1
    max_key = max(new, key=new.get)
    return max_key
 
       
arr=[7, 0, 0, 1, 7, 7, 2, 7, 7]
print(majority(arr))
 
#or
def majority(arr):
    cnt=0
    el=0
    for num in arr:
        if cnt==0:
            cnt+=1
            el=arr[i]
        elif el==num:
            cnt+=1
        else:
            cnt-=1
 
    cnt1=arr.count(el) ########doooo check
    if (cnt1>(len(arr)/2)):
        return el
    return -1
 
       
arr=[7, 0, 0, 1, 7, 7, 2, 7, 7]
print(majority(arr))
#OR main  also called moore's algorithm
def majority(arr):
    cnt=0
    el=-1
    for num in arr:
        if cnt==0:
            cnt+=1
            el=arr[num]
        elif el==num:
            cnt+=1
        else:
            cnt-=1
 
    cnt1=0
    for i in range(len(arr)):
        if (arr[i]==el):
            cn1+=1
    if (cnt1>(len(arr)/2)):
        return el
    return -1
 
       
arr=[7, 0, 0, 1, 7, 7, 2, 7, 7]
print(majority(arr))
 
 
#Kadane's Algorithm : Maximum Subarray Sum in an Array
def kadane(arr):
    sums=0
    maxi=float('-inf') #negative infinity
    for i in range(len(arr)):
        if sums>maxi:
            maxi=sums
        if sums<0:
            sums=0
    return maxi
arr=[2, 3, 5, -2, 7, -4]
print(kadane(arr))
 
 
##  Stock Buy And Sell
def stock(arr):
    maxPro=0
    mini=float('inf') #+vq infinity
    for i in range(len(arr)):
        mini=min(mini,arr[i])
        maxPro=max(maxPro,arr[i]-mini)
    return maxPro
arr=[7,1,5,3,6,4]
print(stock(arr))

#Next Permutation
#1st find pivot ele means start from last and check whio is arr[i]<arr[i+1]
#2nd index=-1 return revser of arr
#3rd now start from last and then arr[index]<arr[i] then swap break
#reverse the index+1 array and return 

def permutation(arr):
    index = -1
    n = len(arr)
    
    # 1. FIND THE BREAKPOINT (Pivot)
    for i in range(n-2, -1, -1):
        if arr[i] < arr[i+1]:
            index = i
            break
            
    # 2. IF NO BREAKPOINT, REVERSE THE WHOLE THING
    # This must be outside the first loop!
    if index == -1:
        arr.reverse()
        return arr
        
    # 3. FIND THE SUCCESSOR AND SWAP
    # This must be outside the first loop!
    for i in range(n-1, index, -1):
        if arr[index] < arr[i]:
            arr[index], arr[i] = arr[i], arr[index]
            break
            
    # 4. REVERSE THE TAIL
    arr[index+1:] = reversed(arr[index+1:])
    return arr

arr = [1, 3,2]
print(permutation(arr)) # Correct Output: [1, 3, 2]


#Longest Consecutive Sequence
def longest(arr):
    if not arr:
        return 0
    s=set(arr)
    maxi=0
    for num in arr:
        if num-1 not in s:
            cnt=1
            while num+1 in s:
                num+=1
                cnt+=1
            maxi=max(maxi,cnt)
    return maxi
            

arr=[100,4,200,1,3,2]
print(longest(arr))

#N/3
def longest(arr):
        cnt1=0
        cnt2=0
        el1=-1
        el2=-1
        n=len(arr)
        for num in arr:
            if cnt1==0:
                el1=num
                cnt1+=1
            elif cnt2==0:
                el2=num
                cnt2+=1
            elif el1==num:
                cnt1+=1
            elif el2==num:
                cnt2+=1
            else:
                cnt1-=1
                cnt2-=1
        cnt11=0
        cnt22=0
        r=[]
        for i in range(len(arr)):
            if el1==arr[i]:
                cnt11+=1
            elif el2==arr[i]:
                cnt22+=1
        if cnt11 > n // 3: r.append(el1)
        if cnt22 > n // 3: r.append(el2)
        return r      

arr=[3,2,3]
print(longest(arr))

#3 sums
def threesum(arr):
    arr.sort()
    n=len(arr)
    new=[]
    for i in range(n-2):
        if i==0 or (i>0 and arr[i]!=arr[i-1]):
            sum_a=0-arr[i]
            low=i+1
            high=n-1
            while low<high:
                if arr[low]+arr[high]==sum_a:
                    r=[]
                    r.append(arr[low])
                    r.append(arr[high])
                    r.append(arr[sum_a])
                    new.append(r)
                    while low<high and arr[low]==arr[low+1]:
                        low+=1
                    while low<high and arr[high]==arr[high-1]:
                        high-=1
                    low+=1
                    high-=1
                elif arr[low]+arr[high]<sum_a:
                    low+=1
                else:
                    high-=1
    return new
  
arr=[-1,0,1,2,-1,-4]
print(threesum(arr))

#####  Another 3 sum where sum the sum ==k
def threesum(arr,k):
    arr.sort()
    n=len(arr)
    new=[]
    for i in range(n-2):
        if arr[i]==arr[i-1]:
            continue

        low=i+1
        high=n-1
        while low<high:
            s=arr[i]+arr[low]+arr[high]
            if s==k and (arr[i],arr[low],arr[high]) not in new:
                r=[]
                r.append(arr[low])
                r.append(arr[high])
                r.append(arr[i])
                new.append(r)
                low+=1
                high-=1
            elif s<k:
                low+=1
            else:
                high-=1
    return new
  
arr=[-1 , 2, 1, -4]   
k=2
print(threesum(arr,k))


###4 sum
def foursum(arr,X):
    arr.sort()
    n=len(arr)
    r=[]
    for i in range(n):
        if i>0 and arr[i]==arr[i-1]:
            continue
        for j in range(i+1,n):
            if j!=i+1 and arr[j]==arr[j-1]:
                continue
            k=j+1
            l=n-1
            while k<l:
                new=[]
                sums=[]
                sums=arr[i]+arr[j]+arr[k]+arr[l]
                if sums==X:
                    new.append(arr[i])
                    new.append(arr[j])
                    new.append(arr[k])
                    new.append(arr[l])
                    r.append(new)
                    while k<l and arr[k]==arr[k+1]:
                        k+=1
                    while k<l and arr[l]==arr[l-1]:
                        l-=1
                    k+=1
                    l-=1
                elif sums<X:
                    k+=1
                else:
                    l-=1
    return r
                    
                
  
arr = [-1, 0, 1, 2, -1, -4]
X=4
print(foursum(arr,X))

#Length of the longest subarray with zero Sum
def largestsub(arr):
    n=len(arr)
    current_sum=0
    hash_map={}
    max_length=0
    
    for i in range(n):
    
        current_sum+=arr[i]
        if current_sum==0:
            max_length=i+1
        rem=current_sum-0
        if rem in hash_map:
            length=i-hash_map[current_sum]
            max_length=max(length,max_length)
        if current_sum not in hash_map:
            hash_map[current_sum]=i
    return max_length

arr=[6, -2, 2, -8, 1, 7, 4, -10]
print(largestsub(arr))


#Count the number of subarrays with given xor K
def subarray(arr):
    xr=0
    # hash_map=defaultdict(int)
    hash_map={}
    hash_map[0]=1
    count=0
    for i in range(len(arr)):
        xr=xr^arr[i]
        target=xr^k

        if target in hash_map:
            count+=hash_map[target]
        #hash_map[xr]+=1
        hash_map[xr] = hash_map.get(xr, 0) + 1
    return count
    
arr=[4, 2, 2, 6, 4]
k=6
print(subarray(arr))

#Find the repeating and missing numbers

class Solution:
    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):
        
        # Size of the array
        n = len(nums)

        # Sum of first n natural numbers
        SN = (n * (n + 1)) // 2

        # Sum of squares of first n natural numbers
        S2N = (n * (n + 1) * (2 * n + 1)) // 6

        """ Calculate actual sum (S) and sum 
            of squares (S2) of array elements """
        S = 0
        S2 = 0
        for num in nums:
            S += num
            S2 += num * num

        # Compute the difference values
        val1 = S - SN

        # S2 - S2n = X^2 - Y^2
        val2 = S2 - S2N

        # Calculate X + Y using X + Y = (X^2 - Y^2) / (X - Y)
        val2 = val2 // val1

        """ Calculate X and Y from X + Y and X - Y
            X = ((X + Y) + (X - Y)) / 2
            Y = X - (X - Y) """
        x = (val1 + val2) // 2
        y = x - val1

        # Return the results as [repeating, missing]
        return [int(x), int(y)]

nums = [3, 1, 2, 5, 4, 6, 7, 5]

# Create an instance of Solution class
sol = Solution()

result = sol.findMissingRepeatingNumbers(nums)

# Print the repeating and missing numbers found
print(f"The repeating and missing numbers are: {{{result[0]}, {result[1]}}}")


##Count Reverse Pairs
#simple
def reversing(arr):
    n=len(arr)
    cnt=0
    for i in range(n):
        for j in range(i+1,n): 
#The condition a[i]>2×a[j] isn't a general rule for all programming problems; it is the specific rule defined by this particular problem (often called "Reverse Pairs"
            if arr[i]> 2*arr[j]:
                cnt+=1
    return cnt

arr=[1,3,2,3,1]
print(reversing(arr))

####log(n) merge doooooooooooooooooo
####Count inversions in an array  ---dooooo4

#Maximum Product Subarray in an Array
def reversing(arr):
    n=len(arr)
    maxPrice=arr[0]
    minPrice=arr[0]
    res=arr[0]
    for i in range(1,n):
        curr=arr[i]
        if curr<0:
            maxPrice,minPrice=minPrice,maxPrice
        maxPrice=max(curr,maxPrice*curr)
        minPrice=min(curr,minPrice*curr)
        
        res=max(res,maxPrice)
    return res
arr=[1,2,-3,0,-4,-5]
#arr=[2, 3, -2, 4]
print(reversing(arr))

#reverse number
def reversing(n):
    reversed_num=0
    is_negative=False
    if n<0:
        is_negative=True
        n=n*-1
    while n>0:
        rev=n%10
        reversed_num=(reversed_num*10)+rev
        n//=10
        
    if is_negative:
        return reversed_num*-1
    return reversed_num
    
n=12345
print(reversing(n))