import json

my_json = '/Users/astha/PycharmProjects/tutorialProject/Projects/Text Files/data.json'
data_payload = [
  {'interesting message': 'What is JSON? A web application\'s little pile of secrets.',
   'follow up': 'But enough talk!'}
]

with open(my_json, 'w') as data_json:
    json.dump(data_payload, data_json)

with open(my_json) as data_json_read:
    json_read = json.load(data_json_read)
    print(json_read)
