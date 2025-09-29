class SearchEngineEntry:
    secure_prefix = "https://"

    def __init__(self, web_url):  # called when codecademy and wikipedia are created
        self.url = web_url

    def secure(self):
        return "{prefix}{site}".format(prefix=self.secure_prefix, site=self.url)


codecademy = SearchEngineEntry("www.codecademy.com")  # web_url passed here while creating the object
wikipedia = SearchEngineEntry("www.wikipedia.org")

print(codecademy.secure())
# prints "https://www.codecademy.com"

print(wikipedia.secure())
# prints "https://www.wikipedia.org"
