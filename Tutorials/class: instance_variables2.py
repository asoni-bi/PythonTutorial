class Store:
    road = "Kings road"

# if below constructor is removed, python will give a warning for self.road in get_address()
# and for self.post_code in get_full_address
# it is a good practice to include this constructor
# because whenever an object of the class will be created,
# the instance variables(whether created inside or outside class) will be initialized with value None
    def __init__(self):
        self.address = None  # instance var created inside class
        self.post_code = None  # instance var created outside class
        self.store_name = None  # instance var created outside class

    def get_address(self):
        self.address = self.store_name + ", " + self.road
        return self.address

    def get_full_address(self):
        full_address = self.address + ", " + self.post_code
        return full_address

alternative_rocks = Store()
isabelles_ices = Store()


alternative_rocks.store_name = "Alternative Rocks"
isabelles_ices.store_name = "Isabelle's Ices"

alternative_rocks.post_code = "W5 2JP"
isabelles_ices.post_code = "W5 2JS"

print(alternative_rocks.get_address())
print(isabelles_ices.get_address())
print("------------------------------------------------------")

print(alternative_rocks.get_full_address())
print(isabelles_ices.get_full_address())

