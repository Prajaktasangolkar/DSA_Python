#Remove Outermost Parentheses
def parentheses(s):
    cnt=0
    maxi=""
    for i in range (len(s)):
        if s[i]=="(":
            cnt+=1
            if cnt>1:
                maxi+=s[i]
        if s[i]==")":
            cnt-=1
            if cnt>0:
                maxi+=s[i]
    return maxi
s="()(()())(())"
print(parentheses(s))

#Reverse Words in a String
def reversing(s):
    m=s.split(' ')
    n=m[::-1]
    k=' '.join(n)
    return k
s="welcome to the jungle"
print(reversing(s))

def reverse(s):
#     return s[::1]
    words=s.split('.')
    words=words[::-1]
    s1='.'.join(words)
    return s1

s='i.like.this.program.very.much'
reverse(s)

#Largest Odd Number in a String.
def largestodd(s):
    s=int(s)
    while s>0:
        rev=s%10
        print(rev,"rev")
        if rev%2!=0:
            return str(s)
        s=s//10
    return ''
s="504"
print(largestodd(s))

#Longest Common Prefix
def largest(s):
    s.sort()
    n=len(s)
    output=''
    for i in range(len(s[0])):
        x=s[0]
        y=s[n-1]
        if x[i]==y[i]:
            output+=x[i]
        elif output=='':
            return -1
    return output 
s=["flower","flow","flight"]
print(largest(s))

#Isomorphic String
def isomorphic(s,t):
    d={}
    for i in range(len(s)):
        char1,char2=s[i],t[i]
        if char1 not in d:
            if char2 in d.values():
                return False
            d[char1]=char2
        elif d[char1]!=char2:
            return False
    return True
        
s = "paper"
t = "title"
#s='fgg' ,t='abb'
print(isomorphic(s,t))

#Check if one string is rotation of another

def rotation(s,goal):
    for i in range(len(s)):
        s=s[i:]+s[:i]
        print(s,"new")
        if s==goal:
            return True
    return False
        
        
s = "rotation", 
goal = "tionrota"
#s='fgg' ,t='abb'
print(rotation(s,goal))

#or
def rotations(s,goal):
    if len(s)!=len(goal):
        return False
    print(s+s,"s")
    if goal in (s+s):
        return True
    return False
        
        
s = "rotation", 
goal = "tionrota"
#s='fgg' ,t='abb'
print(rotations(s,goal))

# Check if two Strings are anagrams of each other

def anagram(s1,s2):
    freq=[0]*256
    for i in range(len(s1)):
        freq[ord(s1[i])]+=1
    for i in range(len(s2)):
        freq[ord(s2[i])]-=1
    for i in range(256):
        if freq[i]!=0:
            return False
    return True
    
s1='CAT'
s2='ACT'
print(anagram(s1,s2))


#1. Simple Character Count (Manual Loop)
def counting(text):
    counts={}
    for char in text:
        if char in counts:
            counts[char]+=1
        else:
            counts[char]=1
    return counts
    
text="banana"
print(counting(text))