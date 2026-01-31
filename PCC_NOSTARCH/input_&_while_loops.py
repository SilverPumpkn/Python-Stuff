# message = print("Tell me something and i will repeat it back to you: \n")
# message = input("Enter message here: ")
# print(message)

# height = input("How tall are you, in inches? ")
# # height = int(height)

# if int(height) >= 36:
#     print("\nYou're tall enough to ride!")
# else:
#     print("\nYou'll be able to ride when you're a little older.")

#########Restaurant##################

# print("Hello, how many people are in your dinner group?")

# group = input("Enter number here: ")

# if int(group) > 8:
#     print("Sorry, you would have to wait for the table")
# else:
#     print("Great, your table is ready")

# current_number = 1
# while current_number <= 5:
#     print(current_number)
#     current_number += 1


# Pizza_toppings = input("Enter a topping of your choice: \n")
# while True:
#     if Pizza_toppings != "quit":
#         print("We will add "+ Pizza_toppings+ " to your pizza")
#         Pizza_toppings = input("Type quit if you've finished adding toppings to your pizza or add more topping of your choice next: ")
#     else:
#         print("added all the toppings, your pizza is ready")

# prompt = "\n What topping would you like to add to your pizza?"
# prompt+="\nEnter 'quit' when you are finished: "
# while True:
#     topping=input(prompt)
#     if topping!='quit':
#         print("I'll add "+topping+" to your pizza.")
#     else:
#         break

# unconfirmed_users = ['Candace', 'Alice', 'Brian']
# confirmed_users = []

# while unconfirmed_users:
#     current_users = unconfirmed_users.pop()
#     print("Verifying user: " + current_users.title())
#     confirmed_users.append(current_users)

# print("\nThe following users have been confirmed:")
# for confirmed_user in confirmed_users:
#     print(confirmed_user.title())

responses = {}

polling_active = True
while polling_active:
    name = input("\nWhat is your name?")
    response = input("Which Mountain would you like to climb someday")

    responses[name] = response

    repeat = input("Would you like another person to respond?(yes/no)")
    if repeat == 'no':
        polling_active = False

    print("\n--- Poll Results ---")
    for name, response in responses.items():
        print(name + " would like to climb " + response + ".")

