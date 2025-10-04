import os

doc_path = os.path.expanduser('~/Documents')

if not os.path.exists(doc_path):
    os.makedirs(doc_path)


#expected output
#print('------ Student Record Menu------')
#print('1. Register Student')
#print('2. Open Student Record')
#print('3. Exit')
#print('Enter your choice: ')


#student record expected output
#print('Student No.: ') #registered student no
#print('Full Name: ') #registered full name
#print('Program: ') #registered program
#print('Age: ') #registered age
#print('Gender: ') #registered gender
#print('Birthday: ') #registered birthday
#print('Contact No.: ') #registered contact no


#student register expected output
#print('Enter Student No.: ') #student no input
#print('Enter Full Name: ') #full name input
#print('Enter Program: ') #program input
#print('Enter Age: ') #age input
#print('Enter Gender: ') #gender input
#print('Enter Birthday: ') #birthday input
#print('Enter Contact No.: ') #contact no input

while True:
    print('------ Student Record Menu------')
    print('1. Register Student')
    print('2. Open Student Record')
    print('3. Exit')
    
    choice = print('Enter your choice [1 / 2 / 3]: ')

    if choice == '1':
        

    



