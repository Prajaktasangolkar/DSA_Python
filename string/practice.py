def parentheses(s):
    cnt=0
    maxi=""
    for i in s:
        if i=="(":
            cnt+=1
            if cnt>1:
                maxi+=i
        elif i==")":
            cnt-=1
            if cnt>0:
                maxi+=i
    return maxi
s="()(()())(())"
print(parentheses(s))

def reversing(s):
   m=s.split(" ")
   n=m[::-1]
   k=" ".join(n)
   return k
s="welcome to the jungle"
print(reversing(s))

def reversing(s):
    s=int(s)
    while s>0:
        rev=s%10
        print("rev",rev)
        if rev %2!=0:
            return str(s)
        s=s//10
    return ""
s="534"
print(reversing(s))

def reversing(s):
    s.sort()
    n=len(s[0])
    m=len(s)
    output=''
    for i in range(n):
        x=s[0]
        y=s[m-1]
        if x[i]==y[i]:
            output+=x[i]
        elif output=="":
            return -1
    return output
s=["flower","flow","flight"]
print(reversing(s))



