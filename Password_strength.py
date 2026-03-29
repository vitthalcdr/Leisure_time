import time

passwords = []
while True:
    Numbers = 0
    Uppercase = 0
    Lowercase = 0
    Symbols = 0
    Spaces = 0
    time.sleep(2)
    print("\nPassword must contain atleast one Uppercase, one Lowercase, one Number, one Symbol \n\nTo end please press spacebar and then enter key\n")
    time.sleep(2)
    pas = str(input("Enter your password :"))
    for i in pas:
        if 65<=ord(i)<=90:
            Uppercase = 1
        elif 97<=ord(i)<=122:
            Lowercase = 1
        elif 48<=ord(i)<=57:
            Numbers = 1
        elif i == " ":
            Spaces = 1
        elif 33<=ord(i)<=47 or 58<=ord(i)<=64 or 91<=ord(i)<=96 or 123<=ord(i)<=126:
            Symbols = 1
    time.sleep(2)
    if pas == " ":
        break
    elif Spaces == 1:
        print("Invalid input, Try again!")
        continue
    elif Uppercase + Lowercase + Numbers + Symbols == 4 :
        print("Strong Password! \nYour password has been saved successfully.")
        passwords.append(pas)
        continue
    elif Uppercase + Lowercase + Numbers + Symbols == 3 :
        if Uppercase == 0:
            print("Medium password, try adding a Uppercase character.")
            continue
        elif Lowercase == 0:
            print("Medium password, try adding a lowercase character.")
            continue
        elif Numbers == 0:
            print("Medium password, try adding a number.")
            continue
        elif Symbols == 0:
            print("Medium password, try adding a symbol.")
            continue
    elif Uppercase + Lowercase + Numbers + Symbols == 2 or Uppercase + Lowercase + Numbers + Symbols == 1  :
        if Numbers == 0 and Symbols == 0:
            print("Weak Password, try adding Number and Symbol.")
            continue
        else:
            print("Weak Password, Try again!")
            continue
    else:
        print("Sorry! Try again.")
        continue
print("Your passwords are :",passwords)
time.sleep(5000)
