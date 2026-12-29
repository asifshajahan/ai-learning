import os
from dotenv import load_dotenv

load_dotenv()

saved_user = os.getenv("APP_USER")
saved_password = os.getenv("APP_PASSWORD")

username = input("Username: ")
password = input("Password: ")

if username == saved_user and password == saved_password:
    print("Login success")
else:
    print("Wrong details")