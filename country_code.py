count_ycode = {'India': '+91',
                'Australia': '+61',
                'Nepal': '+977'}

# Search for india
print("Country code for india - ")
print(count_ycode.get('India' , 'Not found'))

# Search for japan
print("Country code for Japan - ")
print(count_ycode.get('Japan' , 'Not found'))