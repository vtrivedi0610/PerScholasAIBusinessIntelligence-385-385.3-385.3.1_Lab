# This variable contains path for my file
contact_file = 'data/contact.txt'


def add_contact():
    name  = input("Enter the contact's name: ")
    phone = input("Enter the contact's phone number: ")
    
    # Open file as f and write to it
    # using a - append mode (To add)
    # opening files with 'with' means it autocloses file for us at end of code block

    with open(contact_file, 'a') as f:
        f.write(f'{name}: {phone}\n')
    
   

    #Print statement to let user know task was successful
    print(f'Success {name} has been added to your contacts!')

def view_contact():
    try:
        with open(contact_file, 'r') as f:
            contacts = f.readlines()

            if not contacts:
                print('Your contact list is empty')
            else:
                print('Your contact list: ')

                for contact in contacts:
                    print(contact, end='')


    except FileNotFoundError:
        raise FileNotFoundError('Your Contaqct List is empty')
    
# Def = define a function
# the parens of function contains passed in information
def main():
   
   # While loop will rn until condition runs false
   #condition 'True', so loop will run forever until we say stop
   while True:
        print('\nConcact List Application:')
        print('1. Add Contact')
        print('2. View Contacts')
        print('3. Quit')
        choice = input('Enter your choice:')

        # If choice 1 add contact, 
        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contact()
        elif choice == '3':
            print('Goodbye') 
            break
        else:
            print('Invalid Choice. Please try again')

# This specific line of code makes sure the function is not run upon import
# ONly run upon calling, not run upon import within another page
if __name__ == "__main__":
    try:
        main()
    except  Exception as e:
        print(f"X Error: {e}")