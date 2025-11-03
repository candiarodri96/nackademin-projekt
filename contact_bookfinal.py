def contactbook():
    # skapa våran dict
    contacts = {
        'Kalle': {'e-mail': 'Kalles@mail.com', 'number': '077077707'},
        'Pelle': {'e-mail': 'Pelle@mail.com','number': '088088808'},
        'Lollo': {'e-mail': 'Lollo@mail.com','number': '099099909'}   #lägger till befintliga kontakter där namnet är key och mail samt nummer är value
    }

    while True:
        print('\nMenu:')
        print('1.Add contact')
        print('2.Show contacts')       # meny med alla alternativ
        print('3.Search contact')
        print('4.Delete contact')
        print('5.Close contactbook')
        
        choice = input('Choose options: ') #input för interaktion med användare så den kan navigera i menyn
        
        if choice == '1':   # if loopar för att ta inmatning av användaren som navigering i menyn 
            name = input('Enter contact name: ').title()    # .title() för att konvertera inmatning av användare ifall de skulle använda sig av liten bokstav i början av namn 
            email = input('Enter contact e-mail: ')
            number = input('Enter contact number: ')
            contacts[name] = {'number': number, 'e-mail': email} #lista med namn och deras värden
            print(f'Contact {name} added.') 

        elif choice == '2':
            print(f'{contacts}') #visa alla kontakter och deras värden

        elif choice == '3':
            search_name = input('Search contact: ').title()
            if search_name in contacts: # skapa ny variabel för att kunna mata ut enstaka kontakter baserat på användarens val
                print(f"{search_name}: {contacts[search_name]['number']}, {contacts[search_name]['e-mail']}")
            else:
                print('There is no such contact in this contact book') # hantering utifall användaren söker efter kontakt som inte finns i kontaktboken

        elif choice == '4':
            del_name = input('Delete contact: ').title()      # ny variabel för att kunna ta in data så vi vet vem som ska tas bort ur kontaktboken
            if del_name in contacts: 
                del contacts[del_name]                       # här blir del_name en nyckel för att ta bort kontakt ur dict contacts
                print(f'{del_name} is deleted.')             # och hakparanteserna hjälper till att komma åt dict

        elif choice == '5':
            print('Closing contact book...')
            break
        else:
            print('Use numbers for navigating through menu')   # ifall användaren matar in fel hanterar vi valueerror såhär

contactbook()