print('Im going to ask you a few questions before deciding which house you belong too')
q1 = int(input('Do you like Dawn(1) or Dusk(2)? '))
q2 = int(input(
    'When Im dead, I want people to remember me as?\n' 
    '1) The Good\n'
    '2) The Great\n'
    '3) The Wise\n'
    '4) The Bold\n'
    'Answer here: '
    ))

q3 = int(input(
    'Which kind of instrument most pleases your ear?\n' 
    '1) The violin\n'
    '2) The trumpet\n'
    '3) The piano\n'
    '4) The drum\n'
    'Answer here: '
    ))


Slytherin = 0
Hufflepuff = 0
Ravenclaw = 0
Gryffindor = 0

print(q1)
if q1 == 1:
  Gryffindor +=1
  Ravenclaw +=1
elif q1 == 2:
  Hufflepuff +=1
  Slytherin +=1
else:
  print('Wrong input.')

print(q2)
if q2 == 1:
  Hufflepuff +=2
elif q2 == 2:
  Slytherin +=2
elif q2 == 3:
  Ravenclaw +=2
elif q2 == 4:
  Gryffindor +=2
else:
  print('Wrong input.')

print(q3)
if q3 == 2:
  Hufflepuff +=4
elif q3 == 1:
  Slytherin +=4
elif q3 == 3:
  Ravenclaw +=4
elif q3 == 4:
  Gryffindor +=4
else:
  print('Wrong input.')

houses = {
  'Gryffindor': Gryffindor,
  'Slytherin': Slytherin,
  'Hufflepuff': Hufflepuff,
  'Ravenclaw': Ravenclaw
}

winner = max(houses, key=houses.get)

print('You belong to!!!', winner)