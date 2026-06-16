#password strength checker
p=input("Enter your Password: ")
score=0

#checking the password length
if len(p) >=8:
    score+=1
if len(p)>=12:
    score+=1
if len(p) >=16:
    score+=1

#giving length feedback
if len(p)<8:
    print("Password should be at least 8 characters long")
elif len(p)<12:
    print("Consider increasing length upto 16 characters")
elif len(p)<16:
    print("Better to increase password length")

#checking for uppercase letters 
temp=0
for char in p:
    if char.isupper():
        score+=1
        temp=1
        break
    else:
        temp=0
if temp==0:
    print("Add Uppercase Letters")

#checking for lowercase letters
temp1=0
for char in p:
    if char.islower():
        score+=1
        temp1=1
        break
    else:
        temp1=0
if temp1==0:
    print("Add Lowercase Letters")

#checking for digits
temp2=0
for char in p:
    if char.isdigit():
        score+=1
        temp2=1
        break
    else:
        temp2=0
if temp2==0:
    print("Add Digits")

#checking for special characters
spch = ['!', '?', '.', ',', ';','@', '#', '$', '%', '&', '*','+', '-','=', '/', '<','>', ':','_', '~', '^', '(', ')', '[', ']', '{', '}' ,'|', '\\']
temp3=0
for char in p:
    if char in spch:
        score+=1
        temp3=1
        break
    else:
        temp3=0
if temp3==0:
    print("Add Special Characters")

#Common password check
common_passwords = [
    "password",
    "password123",
    "123456",
    "12345678",
    "123456789",
    "1234567890",
    "qwerty",
    "qwerty123",
    "abc123",
    "admin",
    "administrator",
    "welcome",
    "welcome123",
    "login",
    "iloveyou",
    "monkey",
    "dragon",
    "football",
    "baseball",
    "master",
    "shadow",
    "superman",
    "princess",
    "sunshine",
    "freedom",
    "passw0rd",
    "000000",
    "111111",
    "123123",
    "654321",
    "7777777",
    "888888",
    "999999",
    'letmein'
]
if p.lower() in common_passwords:
    print("Common Password Detected!")
    print("Preferred to choose a less predictable password.")
    score-=2        #Adding a penalty, since the password being entered is common, and can be easily predicted
    print("Deduction of 2 from the score, since your entered password is common")
    if score<0:
        score=0

#returning the password overall feedback
print(f"{score}/7")
if score>=0 and score<=2:
    print("Very weak")
elif score>=3 and score<=4:
    print("Weak")
elif score==5:
    print("Moderate")
elif score==6:
    print("Strong")
elif score==7:
    print("Very Strong")
