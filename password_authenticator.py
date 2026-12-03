# THE PASSWORD AUTHENTICATOR PROJECT
#Getting the username and then askng for the password

import getpass
user_1 = input("Enter the username:")

dataset = {
    "Ali":"1234", "Ahmed":"2233", "Aslam":"4545", "Khalid":"1133"
    }
password=()


for user_names in dataset.keys():
    if user_1 == user_names:
        print("Welcome!", user_1)
        password = getpass.getpass(
            "Enter the password:"
    )
        print("Great! you entered")
        while password != dataset.get(user_names):
            password = getpass.getpass(
                "Enter the password again:"
                )
            if password == dataset.get(user_names):
                print("Great! you entered")



# MORE ABOUT PRACTISE ABOUT THE PASSWORD AUTHENTICATOR
import getpass
name_input= input("Enter  the username:")
database = { "ali":"1133", "ahmed":"4565", "john":"3445"}
password= ()
for names in database.keys():
    if name_input == names:
        print("Welcome!")
        password = getpass.getpass("Enter the user-password:")
        if password == database.get(names):
                        print("Great! you entered")
        while  password != database.get(names):
            password = getpass.getpass("Enter the user-password again:")
            print("Great! you entered")


import getpass
user =input("enter your name:")
dic = {"ali":"234", "danish":"445"}
for name in dic.keys():
    if name == user:
        print("Brilliant")
        password = getpass.getpass("Enter the password:")
        while password != dic.get(name):
            password =getpass.getpass(f"Enter the password again :")
        else:
            print("Great! you entered in to account")