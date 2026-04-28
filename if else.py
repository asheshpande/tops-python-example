'''
1) simple if

if condition:
    statement
else :
    statement
'''
a=int(input("enter a= "))

if a>0:
    print("a is positive number")

else:
    print("a is nagative number")

'''
even odd

'''

a=int(input("enter a="))

if a%2==0:
    print("a is even")

else:
    print("a is odd")

'''
greater number
'''
a=int(input("enter a="))
b=int(input("enter b="))
c=int(input("enter c="))

if a>b:
    if a>c:
        print("a is greater number")

    else:
        print("c is greater number")
elif b>c:
    print(" b is greater number")
    
else:
    print(" c is greater number")
    
        
