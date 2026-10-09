import time

special = ('!','@','#','$','%','^','&','*','(',')','_','+','-','=')
informationSaved = False

# GMAIL

while True:
    time.sleep(0.5)
    email = input('Insert your gmail: ')
    if email[len(email)-10:] != '@gmail.com' or email[:len(email)-10] == '' or ' ' in email[:len(email)-10]:
        print ('Not a valid gmail try again')
    else:
        break

# PASSWORD

while True:
    time.sleep(0.5)
    password = input('Create a password beginning with a capital letter and at least has 12 characters: ')
    if password[0] == password[0].upper() and len(password) >= 12:
        print('Good job!')
        break
    else:
        time.sleep(0.5)
        print('Wrong try again')

informationSaved = True

# LOGIN

while informationSaved:
    time.sleep(0.5)
    loginGmail = input('Log in using your gmail: ')
    time.sleep(0.5)
    loginPassword = input('Log in using your password: ')

    if loginGmail != email or loginPassword != password:
        print('Something went wrong, try again')
    elif loginGmail == email and loginPassword == password:
        time.sleep(0.5)
        print('You have logged in!')
        break


