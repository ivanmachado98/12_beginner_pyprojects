# string concatenation
# suppose we want to create a string that says "subscribe to ____ "

# # save the youtuber name
# youtuber = ""

# # a few ways to do this
# print("suscribe to " + youtuber)
# print("suscribe to {}".format(youtuber))
# print(f"suscribe to {youtuber}")

adj = input("Adjetiv: ")
verb1 = input("Verb: ")
verb2 = input("Verb: ")
famous_person = input("Famous person: ")

madlib = f"Computar programming is so {adj}! It makes me so excited all the \
time because I love to {verb1}. Stay hydrated and {verb2} like you are {famous_person}!"

print(madlib)