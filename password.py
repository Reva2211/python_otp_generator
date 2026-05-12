#password_checker
password=input("enter password:")
upper=0
lower=0
specialchars="!@#$%^&*"
digits=0
for char in password:
    if char.isupper:
        upper+=1
    if char.islower:
        lower+=1
    if char.isdigit:
        digits+=1
    else:
        specialchars+=1
if(len(password)>=8)and upper and lower and digits and specialchars:
    print("password is strong")
elif(len(password)<=6)and (upper or lower) and digits :
    print("password is medium")
else:
    print("password is weak").i need a description and read me using logical operator
