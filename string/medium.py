#Sort characters by frequency

def frequencys(s):
    a=[]
    b=sorted(set(s))
    for i in range(len(b)):
        if b[i] in s:
            a.append(b[i]*s.count(b[i]))
    c=sorted(a)
    print(b,a,c)
    return (''.join(c[::]))
            
s="tree"
print(frequencys(s))

#Maximum Nesting Depth of Parenthesis
def frequencys(s):
    cnt=0
    maxi=0
    for i in range(len(s)):
        if s[i]=="(":
            cnt+=1
            if cnt>1:
                maxi=max(maxi,cnt)
        elif s[i]==")":
            cnt-=1
    return maxi                
            
s="(1+(2*3)+((8)/4))+1"
print(frequencys(s))

#Roman Number to Integer
def roman(s):
    romans = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000,
    }
    res=0
    for i in range(len(s)):
        if i+1<len(s) and romans[s[i]]<romans[s[i+1]]:
            res-=romans[s[i]]
        else:
            res+=romans[s[i]]
    return res
s="MCMXCIV"
print(roman(s))

#Recursive Implementation of atoi()
def atoi(s):
    s=s.strip()
    if not s:
        return 0
    i=0
    sign=1
    num=0
    if s[i]=='+':
        i+=1
    elif s[i]=='-':
        i+=1
        sign=-1
    while i<len(s) and s[i].isdigit():
        num=num*10+int(s[i])
        i+=1
        print(num,"num")
    num=num*sign
    num = max(min(num, 2 ** 31 - 1), -2 ** 31) 
    return num
s=" 12a "
print(atoi(s))

#Count Number of Substrings
def counting(s,k):
    
s="pqpqs"
k=2
print(counting(s,k))


#Count Number of Substrings--->do

#Longest Palindrome in a String
def largest(s):
    resLen=0
    res=''
    for i in range(len(s)):
        l,r=i,i
        #odd no
        while l>=0 and r<len(s) and s[l]==s[r]:
            if(r-l+1)>resLen:
                res=s[l:r+1]
                resLen=r-l+1
            l-=1
            r+=1
        l=i
        r=i+1
        #even no
        while l>=0 and r<len(s) and s[l]==s[r]:
            if(r-l+1)>resLen:
                res=s[l:r+1]
                resLen=r-l+1
            l-=1
            r+=1
    return resLen
            
s="rffrkqyuqfjkxy"
print(largest(s))

#Sum of Beauty of all substring--->do

#palindrome
def palindrome(s):
    if s[::]==s[::-1]:
        return True
    return False
    
s='ababab'
print(palindrome(s))

def palindrome(s):
    left=0
    right=len(s)-1
    while left<=right:
        if s[left]==s[right]:
            return False
        left+=1
        right-=1
    return True
    
s='ababab'
print(palindrome(s))


#duplicate
def duplicate(s):
    s1=''
    for i in range(len(s)-1):
        if s[i]!=s[i+1]:
            s1+=s[i]
    return s1
s='xxyyzxx'
print(duplicate(s))

#remove character

def remove(s,t):
    c=''
    for ch in s:
        if ch!=t:
            c+=ch
    return c
s='xxyyzxx'
t='y'
print(remove(s,t))

def highest(s):
    freq=[0]*256
    maxx=-1
    for i in s:
        ch=ord(i)
        freq[ch]+=1
        #print(freq[ch],i,ord(i),"new")
    for i in range(256):
        if maxx<freq[i]:
            maxx=freq[i]
            c=i
          #  print(maxx)
    return chr(c)
s='aaabbbbbcddb'
print(highest(s))