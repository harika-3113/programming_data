'''#age=int(input())
#if age>=18:
 #   print("eligible")
#else:
# print("not eligible")'''
'''
s=input()
if s=="yes" or s=="present":
    print("present")
else:
    print("absent")
'''  
'''a=1
b=2
a==b
print(a==b)'''
'''a=23
b=17
print(a>=b or a==b)'''
'''nums = list(map(int, input("enter elements with space separation").split()))
for i in nums:
    i+=10
    print(i, end=" ")'''

'''#array operations append delete insert
arr= [10,20,30,40,50]
print("length of array:",len(arr))
arr.append (90)
print("array after append:",arr)
arr.insert (2,25)
print("array after inserting:", arr)'''

'''num1=int(input("enter a value:"))
num2=int(input("enter a value:"))
print("the sum of the values:",num1,num2)'''
'''#signal:
light=input()
if light  == "red":
    print("stop")
elif light == "yellow":
    print("slow")
elif light  == "green":
    print("go")
else:
    print("invalid")       '''
'''#eligible
python=int(input())
maths=int(input())
social=int(input())
age=int(input())'''
'''marks=float(input())
if marks>90:
    print("excellent")
elif marks>70:
    print("good")
elif marks>60:
    print("average")
elif marks>50:
    print("below average")
else:
    print("bad")    '''
'''#rapido bill
km=float(input("enter the distance"))
if 1<= km <=5:
    bill=km*5
    print("rate:5rs per km")
    print("total bill:",bill)
elif 6<= km <=12:
    bill=km*6
    print("rate:6rs per km")
    print("total bill:",bill)    
elif 13<= km <=20:
    bill=km*8
    print("rate:8rs per km")
    print("total bill:",bill)
elif 21<= km <=30:
    bill=km*10
    print("rate:10rs per km")
    print("total bill:",bill)        
elif 30> km  :
    print("ride is not there")
else:
    print("not valid km & bill")'''
#
#print("password:")
'''name="harika"
password="3115"
name=input("harika")
password=int(input("3115"))
print("name:")
print("password:")'''

'''number = input("give number")
print(type(number))'''

'''name =input("name==harika")
password =int(input("password==3115"))
print(name)
print(password)'''

'''name="harika"
password="3115"
name_input=input("enter your name:")
password_input=(input("enter your pasword:"))
if name_input==name:
    print("name is:",name)
    print("correct==name")
if password_input==password:
    print("passowrd is:",password)
    print("correct==password")'''

arr=list(map(int,input("enter sorted nums:").split()))
key=int(input("enter the elements to be searched:"))
left=0
right= len(arr)-1
found=False
while left <=right :
    mid =(left+right)//2
    if arr [mid]==key:
        print("element found at index :", mid)
        found=True
        break
    elif key<arr[mid]:
        right=mid-1
    else:
        left =mid+1
if not found:
    print("element is not found !")        
