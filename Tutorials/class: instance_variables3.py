class Human:
    # constructor __init__ : called when the object of the class is created
    def __init__(self, a, b):
        self.last_name = b  # we created an instance variable last_name
        self.first_name = a  # we created an instance variable first_name

    def getfullname(self):
        return self.first_name + self.last_name
# variables in methods or constructor of the same class (here the constructor __init__)
# can be accessed by other methods of the same class

    def is_dancing(self):
        print(self.getfullname() + " is Dancing")


person1 = Human("Astha", "Soni")
person2 = Human("Madan", "Lal")


print(person1.getfullname())  # we now don't need to pass arguments while calling methods
person1.is_dancing()          # esp useful when there are multiple functions using the same variables
                              # here we "Astha" and "Soni" once while creating the object person1
                              # and then these are used by getfullname() and is_dancing() functions
