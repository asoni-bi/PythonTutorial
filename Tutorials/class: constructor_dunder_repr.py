class Employee():
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return self.name


argus = Employee("Argus Filch")
print(argus)
# prints "Argus Filch"
