# Dog class

class Dog:

 # Class variable (common for all dogs)

 species = "Dog"

 # Constructor with two instance variables

 def __init__(self, name, breed):

  self.name = name # instance variable

  self.breed = breed # instance variable

 # Method to display details

 def show_details(self):

  print(f"Name: {self.name}, Breed: {self.breed}, Species: {Dog.species}")

 # Creating two dog objects

dog1 = Dog("Bruno", "Labrador")

dog2 = Dog("Max", "German Shepherd")

# Displaying details

dog1.show_details()

dog2.show_details()