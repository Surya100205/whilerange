#while loop
'''a=10
while a<1:
    print(a)'''



'''a=10
while a>1:
    print(a)'''

'''a=10
while a>1:
    print("True")'''

'''a=10
while a>1:
    print(a)
    a=a-1'''
    
'''a=10
while a>=1:
    print(a)
    a=a-1'''

'''a=10
while a>1:
    a=a-1
    print(a)'''

'''a=20
while a>1:
    a=a-1
print(a)'''

'''a=30
while a>5:
    print(a)
    a=a+5'''

'''a=30
while a>5:
    print(a)
    a-=1'''


'''a=10
while a<40:
    print(a)
    a+=1'''
    
'''a="python"
while a:
    print(a)'''


#range()
#sart-stop-step

'''for i in range(21):
    print(i,end=" ")'''

'''for i in range(5,31):
    print(i)'''


'''for i in range(0,20,2):
    print(i,end=" ")'''

'''for i in range(5,50,5):
    print(i,end=" ")'''
    
'''for i in range(3,30,3):
    print(i,end=" ")'''



'''while True:
    a=int(input("enter the marks:"))
    if a in range(91,101):
        print("Grade A")
    elif a in range(81,91):
        print("Grade B")
    elif a in range(71,81):
        print("Grade C")
    elif a in range(50,71):
        print("Grade D")
    elif a in range(0,50):
        print("Fail")'''

'''count=0
c=0
while True:
    a=int(input("enter the students:"))
    for i in range(1,a+1):
        status=input(f"Status of {i}:")
        if status=="P":
            count+=1
        if status=="A":
            c+=1
    print("Total Present",count)
    print("Total Ab",c)
    print("Total",a)'''

'''S=int(input("enter the student:"))
p=0
a=0
for i in range(1,S+1):
    status=input(f"student status{i} p or a :")
    if status=="p":
        p+=1
    elif status=="a":
        a+=1
print("________________ATTENDENCE REPORT__________________")
print("Total students",S)
print("Total present",p)
print("Total absent",a)'''
