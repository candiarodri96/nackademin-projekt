import pandas as pd

df = pd.read_csv(r"C:\Users\sebas\python projekt from okt o fram\pokemonn.csv")

# Markerar print med #TODO för att enklare lokalisera print funktionen

### Print av kolumn ###
### Printar ut hela listan med hjälp av to_string, ### 
### annars kortas listan ner ###

# print(df.to_string())  #TODO


### MEDELVÄRDE ###
# Räknat ut medellängden på alla pokemons
mean_height = df['Height'].mean() #TODO
print(f'The mean height is {mean_height} m') #TODO


### Filtrering ###
# Hämta endast ut pokemons med Fire som type1
fire_pokemon = df[df['Type1'] == 'Fire'] #TODO
print(fire_pokemon)#TODO

### gruppering ###
pokemon_w_type2 = df[df['Type2'].notna()]
type2_counter = pokemon_w_type2.groupby('Type2').size()
print(f'Number of types w {type2_counter}')
type2_counter.to_csv(r"C:\Users\sebas\python projekt from okt o fram\type2_analysis.csv", header=['Count'])