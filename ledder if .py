rnum=int(input(" enter roll number = "))
sname=input("enter student name=")
s1=int(input("enter marks subject 1="))
s2=int(input("enter marks subject 2="))
s3=int(input("enter marks subject 3="))

total=s1+s2+s3
per=total/3

print("student roll number=",rnum )
print("student name = ", sname)
print("total marks= ",total)
print("persantage of student=",per)

if per>=70:
    print("distiction")
elif per>=60:
    print("first class")
elif per>=50:
    print("second class")
else: 
    print(" fail")
    
