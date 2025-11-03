def guess_the_nbr():
    import random # import av random bibliotek, för att få programmet att slumpa fram något
    secret_num = random.randint (1, 100) # # Variabeln inne håller nu random och randit, randit för siffror
    attemped = [] # Tom lista för alla gissningar
    attemped.append # Append för att lägga till i listan
    
    while True:
       try:
           guess = int(input('Guess the secret number: '))
           attemped.append(guess) # Här berättar vi 
           if guess > secret_num: # användning av >< för att hjälpa användaren komma närmre svaret
              print('Too high, try again')
           elif guess < secret_num:
              print('Too low, try again: ')
           else:
              print(f'You won, amount of guesses: ', len(attemped)) # len för att visa antalet gissningar i våran lista som heter attemped
              break       # stoppa loop
       except ValueError: # Error hantering ifall användare matar in annat än siffror
           print('only numbers')
       except Exception:
           print('Something went wrong')

guess_the_nbr()
