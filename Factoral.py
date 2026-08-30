#factoral 
'''a=int(input("Enter the value"))
def fact(b):
    r=1
    for i in range(2,b+1):
        r*=i
    return r
print(fact(a))'''

#secnod method
'''a=int(input("Enter the value"))
def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)
print(fact(a))'''

#palindrome of a number and string using function
def palindromenumber(a):
    lastdigit=0
    while(a>0):
        remainder=a%10
        lastdigit=(lastdigit*10)+remainder
        a//=10
    return lastdigit
    
def palindromestring(string1):
    reverse=string1[ : :-1]
    return reverse

a=int(input("Enter a number: "))
palindrome_number=palindromenumber(a)
temp = a
if(palindrome_number==temp):
    print("It is a palindrome")
else:
    print("It is not a palindrome")
string1=input("Enter the string: ")
palindrome_string=palindromestring(string1)
temp=string1
if(palindrome_string==temp):
    print("It is a palindrome")
else:
    print("It is not a palindrome")    