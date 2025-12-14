import random
import string

lenght=int(input("enter the lenght of the password you want: "))
st=""
char=input("Do you want letters : yes or no : ")
if char=="yes":
    st+=random.choice(string.ascii_letters)
number=input("Do you want numbers : yes or no : ")
if number=="yes":
    st+=random.choice(string.digits)  
symbol=input("Do you want symbols : yes or no : ")
if symbol=="yes":
    st+=random.choice(string.punctuation)
password=random.choices(st,k=lenght)
print("".join(password))