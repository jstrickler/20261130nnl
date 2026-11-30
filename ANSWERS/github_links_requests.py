import requests

URL = "https://www.github.com/"

response = requests.get(URL)

if response.ok:
    link_count = response.text.count('href')
    print(f"There are {link_count} links on the github main page")
else:
    print(f"Unable to connect to {URL}", response.reason)
