# variable declaration
num= int(input('enter the total number of people'))
bill= float(input('enter the amount '))

# tip calculation
tip= bill * 0.15
total = bill + tip
per_person = total/ num

print(f'each person owes : {tip} ')




