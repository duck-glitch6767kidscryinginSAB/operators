print('Enter marks obtained in four subjects:')
Math = int(input('Enter marks obtained in math:'))
Language = int(input('Enter marks obtained in language:'))
Hisgeo = int(input('Enter marks obtained in HisGeo:'))
Science = int(input('Enter marks obtained in science:'))
markobtained = Math + Language + Hisgeo + Science
percentage = (markobtained/400)*100
print('Percentage =', percentage)