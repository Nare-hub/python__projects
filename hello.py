'''
Docstring for hello
import requests
response = requests.get("https://api.github.com")
print(response.status_code)


print("hello world:")

age=18

print(age==18)
print(age!=20)
print(age<20)
print(age>=18)

age=25
has_license=False

can_drive = age >=19 or has_license
print(can_drive)


i=1
while i<5:
    print(i)
    i=i+1
    
for i in range(5):
    print("hi")

'''
