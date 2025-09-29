# Restaurant, menus, bill, franchise

from datetime import time


class Menu:

    def __init__(self, name, items, start_time, end_time):
        self.name = name
        self.items = items
        self.start_time = start_time
        self.end_time = end_time

    def __repr__(self):
        return "{} menu is available from {} to {}". format(self.name, self.start_time, self.end_time)

    def calculate_bill(self, purchased_items):
        bill = 0
        for item in purchased_items.keys():
            if item in self.items.keys():
                bill += self.items[item] * purchased_items[item]
        return bill


brunch_items = {
  'pancakes': 7.50, 'waffles': 9.00, 'burger': 11.00, 'home fries': 4.50, 'coffee': 1.50, 'espresso': 3.00, 'tea': 1.00, 'mimosa': 10.50, 'orange juice': 3.50
}
brunch = Menu("brunch", brunch_items, time(hour=11, minute=0), time(hour=16, minute=0))

early_bird_items = {
  'salumeria plate': 8.00, 'salad and breadsticks (serves 2, no refills)': 14.00, 'pizza with quattro formaggi': 9.00, 'duck ragu': 17.50, 'mushroom ravioli (vegan)': 13.50, 'coffee': 1.50, 'espresso': 3.00,
}
early_bird = Menu("early-bird", early_bird_items, time(hour=15, minute=0), time(hour=18, minute=0))

dinner_items = {
  'crostini with eggplant caponata': 13.00, 'caesar salad': 16.00, 'pizza with quattro formaggi': 11.00, 'duck ragu': 19.50, 'mushroom ravioli (vegan)': 13.50, 'coffee': 2.00, 'espresso': 3.00,
}
dinner = Menu("dinner", dinner_items, time(hour=17, minute=0), time(hour=23, minute=0))

kids_items = {
  'chicken nuggets': 6.50, 'fusilli with wild mushrooms': 12.00, 'apple juice': 3.00
}
kids = Menu("kids", kids_items, time(hour=11, minute=0), time(hour=21, minute=0))

print(brunch)
print(brunch.calculate_bill({'pancakes': 1, 'home fries': 1, 'coffee': 1}))

print(early_bird.calculate_bill({'salumeria plate': 2, 'mushroom ravioli (vegan)': 2}))


class Franchise:
    def __init__(self, address, menus):
        self.address = address
        self.menus = menus

    def __repr__(self):
        return self.address

    def available_menus(self, arrival_time):
        available = []
        for menu in self.menus:
            if menu.start_time <= arrival_time <= menu.end_time:
                available.append(menu)
        return available


menus_list = [brunch, early_bird, dinner, kids]
flagship_store = Franchise("1232 West End Road", menus_list)
new_installment = Franchise("12 East Mulberry Street", menus_list)

print(flagship_store.available_menus(time(hour=15, minute=0)))


class Business:
    def __init__(self, name, franchise_list):
        self.name = name
        self.franchise_list = franchise_list

    def __repr__(self):
        return "Welcome to " + self.name


business1 = Business("Basta Fazoolin' with my Heart", [flagship_store, new_installment])

arepas_items = {
  'arepa pabellon': 7.00, 'pernil arepa': 8.50, 'guayanes arepa': 8.00, 'jamon arepa': 7.50
}

arepas_menu = Menu("arepas", arepas_items, time(hour=10, minute=0), time(hour=20, minute=0))
arepas_place = Franchise("189 Fitzgerald Avenue", [arepas_menu])

business2 = Business("Take a' Arepa", [arepas_place])
print("_____________________________________")
print(business1)
print(business1.franchise_list[1].menus[2])
print()
print(business2)
print(business2.franchise_list[0].menus[0])

