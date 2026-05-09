import time
import random

num = random.randint(1000, 9999)
data=[]
admin_info=["om patil","8451849068"]
cars=["lanbo","buctti","rose","furrai"]
def admin_panel(**condition):
  print("hi admin")
  print("\n")
  for i in cars:
   print("we have this one ",i)
  print("you want change ")
  x=input("")
  if x =="yes":
   print(cars)
   y=input("what you chage :")
   cars.append(y)
   print("plese wite")
   time.sleep(6)
   print("secssesful update")
   print(cars)


def coustmer_panel(**all):
   for i in cars:
    print("\n",i)
   while True:
    t=input("what car you want :")
    if t in cars :
     break
    else:
     print("only in this cars")
   print(num,"this your car number:)")
   x=input("your chage number for the 10000:)")
   if x=="yes":
    c=input("chouse your plte :")
    print(c," is ok")
   else:
    print("ok..")

def login_panel(**om):
    name=input("enter your name :")
    while True:
     password=input("enter your password :")
     if len(password) >=8:
      break
     else:
       print("password must 8 letter and num 8 :")
    if name and password in admin_info:
      admin_panel()
    else:
      coustmer_panel()

login_panel()
