def reversing(n):
    reversed_num=0
    while n>0:
        rev=n%10
        reversed_num=(reversed_num*10)+rev
        n//=10
    return reversed_num
    
n=12345
print(reversing(n))