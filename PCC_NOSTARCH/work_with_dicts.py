# alien_0 = {'x_positon': 0, 'y_position':25, 'speed':'slow'}

# print('Original x-position: '+ str(alien_0['x_positon']))

# if alien_0['speed'] == 'slow':
#     x_increment = 1

# elif alien_0['speed'] == 'medium':
#     x_increment = 2

# else:
#     x_increment = 3

# alien_0['x_position'] = alien_0['x_positon'] + x_increment

# print('New x-position: ' + str(alien_0['x_position']))
# user_0 = {
#     'username': 'efermi',
#     'first': 'enrico',
#     'last': 'fermi',
#     }
# for key, value in user_0.items():
#     print("\nkey: "+ key)
#     print("\nvalue: " + value)

# favorite_languages = {
#        'jen': 'python',
#        'sarah': 'c',
#        'edward': 'ruby',
#        'phil': 'python',
#        }

# friends = ['phil','sarah']
# for name in favorite_languages.keys():
#     print(name.title())

#     if name in friends:
#         print("HI "+ name.title() + " I see your favourite langauge is "
#                                     + favorite_languages[name].title())

# for name, language in favorite_languages.items():
#     print(name.title() + "'s favourite language is " + language.title())


# for name in favorite_languages.keys():
#     print(name)


##list of dicts--------------------------------------------------------

# alien_0 = {'color': 'green', 'points': 5}
# alien_1 = {'color': 'yellow', 'points': 10}
# alien_2 = {'color': 'red', 'points': 15}

# aliens = [alien_0, alien_1, alien_2]

# for alien in aliens:
#     print(alien)

# aliens = []

# for alien_numbner in range (0,30):
#     new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
#     aliens.append(new_alien)
# print(aliens)
# print(str(len(aliens)))

# for alien in aliens[0:3]:
#     if alien['color'] == 'green':
#         alien['color'] = 'yellow'
#         alien['speed'] = 'medium'
#         alien['points'] = 10

# for alien in aliens[0:5]:
#     print(alien)
# print("...")


##------------Dict of List--------------------------
# pizza = {
#     'crust': 'thick',
#     'toppings': ['mushrooms','extra cheese']
#         }

# print("you ordered a " + pizza['crust'] + "-crust pizza" +
#         " with the following toppings: ")

# for topping in pizza['toppings']:
#     print("\t" + topping)

# users = {
# 'aeinstein': {
# 'first': 'albert',
# 'last': 'einstein',
# 'location': 'princeton',
#             },
# 'mcurie': {
# 'first': 'marie',
# 'last': 'curie',
# 'location': 'paris',
#         },
#         }
# for username, user_info in users.items():
#     print("\nusername: "  +username)

#     full_name = user_info['first']+ " "+user_info['last'] 
#     Location = user_info['location']

#     print("\tFull name: "+ full_name.title())
#     print("\tLocation: "+ Location.title())


###########Exercise#############
# people = [person0, person1, person2]

person0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
    }

person1 = {
    'username': 'schu',
    'first': 'Sagi',
    'last': 'chu',
    }

person2 = {
    'username': 'Ophia',
    'first': 'Oro',
    'last': 'phia',
    }

people = [person0, person1, person2]

for users in people:
    print(users)
    for key, values in users.items():
        print("\t" + key +" : "+ values)
        # print