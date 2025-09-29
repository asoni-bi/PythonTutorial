gamers = []


def add_gamer(gamer, gamers_list):
    if gamer.get("name") and gamer.get("availability"):
        gamers_list.append(gamer)
    return gamers_list


kimberly = {"name": "Kimberly Warner", "availability": ["Monday", "Tuesday", "Friday"]}
gamers = add_gamer(kimberly, gamers)
gamers = add_gamer({'name': 'Thomas Nelson', 'availability': ["Tuesday", "Thursday", "Saturday"]}, gamers)
gamers = add_gamer({'name': 'Joyce Sellers', 'availability': ["Monday", "Wednesday", "Friday", "Saturday"]}, gamers)
gamers = add_gamer({'name': 'Michelle Reyes', 'availability': ["Wednesday", "Thursday", "Sunday"]}, gamers)
gamers = add_gamer({'name': 'Stephen Adams', 'availability': ["Thursday", "Saturday"]}, gamers)
gamers = add_gamer({'name': 'Joanne Lynn', 'availability': ["Monday", "Thursday"]}, gamers)
gamers = add_gamer({'name': 'Latasha Bryan', 'availability': ["Monday", "Sunday"]}, gamers)
gamers = add_gamer({'name': 'Crystal Brewer', 'availability': ["Thursday", "Friday", "Saturday"]}, gamers)
gamers = add_gamer({'name': 'James Barnes Jr.', 'availability': ["Tuesday", "Wednesday", "Thursday", "Sunday"]}, gamers)
gamers = add_gamer({'name': 'Michel Trujillo', 'availability': ["Monday", "Tuesday", "Wednesday"]}, gamers)
print(gamers)


def build_daily_frequency_table():
    weekday_freq = {"Monday": 0, "Tuesday": 0, "Wednesday": 0, "Thursday": 0, "Friday": 0, "Saturday": 0, "Sunday": 0}
    return weekday_freq


def calculate_availability(gamers_list, available_frequency):
    frequency = available_frequency
    for gamer in gamers_list:
        for day in (gamer.get("availability")):
            if day in frequency.keys():
                frequency[day] = frequency.get(day) + 1
    return frequency


count_availability = build_daily_frequency_table()
availability = calculate_availability(gamers, count_availability)
print(availability)


def find_best_night(availability_table):
    best_night = ""
    highest_availability = max(availability_table.values())
    for key, value in availability_table.items():
        if value == highest_availability:
            best_night = key
    return best_night


game_night = find_best_night(availability)
print(game_night)


def available_on_night(gamers_list, day):
    people_attending = []
    for gamer in gamers_list:
        if day in gamer.get("availability"):
            people_attending.append((gamer.get("name")))
    return people_attending


attending_game_night = available_on_night(gamers, game_night)
print(attending_game_night)


form_email = "Dear {}, we will be playing {} on {}"


def send_email(gamers_who_can_attend, day, game):
    for gamer in gamers_who_can_attend:
        print(form_email.format(gamer, game, day))


send_email(attending_game_night, game_night, "Abruptly Goblins!")

unable_to_attend_best_night = []
for player in gamers:
    person = player.get("name")
    if person not in attending_game_night:
        unable_to_attend_best_night.append(player)

print(unable_to_attend_best_night)
second_night_availability = build_daily_frequency_table()
second_night_availability = calculate_availability(unable_to_attend_best_night, second_night_availability)
second_night = find_best_night(second_night_availability)

print(second_night_availability)
print(second_night)

available_second_game_night = available_on_night(gamers, second_night)

send_email(available_second_game_night, second_night, "Abruptly Goblins!")
