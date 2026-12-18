import time
attempts = 5
username = input("create your username: ")
userattempt = input("confirm your username: ")
password = input("create your password: ")
attempt = input ("confirm your password: ")
while attempts >= 1:
    if password == attempt and username == userattempt:
        print("logging in")
        break
    else:
        print("try again")
        attempts -= 1
        print(attempts + " left.")
        attempt = input ("enter your password: ")
        userattempt = input("enter your username: ")
while True:
    if attempts == 0:
        attempts += 5
        time.sleep(10)
        while attempts >= 1:
            if password == attempt and username == userattempt:
                print("logging in")
            break
        else:
            print("try again")
            attempts -= 1
            print(attempts)
            attempt = input ("enter your password: ")
            userattempt = input("enter your username: ")
    else:
        attempts -= 1
        attempt = input ("enter your password: ")
        userattempt = input("enter your username: ")

