# empty data structure
classroom=[]
# function

def grade():
    if grade >= 80:
        print('Distinction')
    elif 50 >= grade >=79:
        print('Pass')
    else:
        print('Redo')

# using a while loop
while True:
    name=(input('Enter the student name(or exit):'))

    if name.lower()=="exit":
        break
    score = int(input('enter the student score'))


# dictionary to store student data

student={'name: name'
'score:score'
',status:generate_status'}

classroom.append(student)

# iterating the final report

for student in classroom:
    print(f'{student['name']} - {student['score']}: {student['status']}')

      