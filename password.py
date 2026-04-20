#using a while loop to the user passowrd  
correct_password='Brainybots'
password=(input('Enter the correct password to procceed!'))
while password== correct_password:
    print('You entered the correct password.')
    break
else:
    print('you entered a wrong password')
