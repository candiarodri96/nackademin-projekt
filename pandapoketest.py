import pandas as pd

############################ part1 #########################
#data = [100, 105, 106, 201, 205]

#series = pd.Series(data, index=['a', 'b', 'c', 'd', 'e'])


# detta kan vi göra för att ändra värde 
# series.loc['apartment 3'] = 300

# för att hitta värde hos valfri lägenhet 
# print (series.iloc[1])


#för att filtrera
# print(series[series >= 200])  högre än 200
# print(series[series <= 200])   lägre


#print(series)

calories = {'day 1': 1750, 'day 2': 2100, 'day 3': 1700}

series = pd.Series(calories)

print(series)