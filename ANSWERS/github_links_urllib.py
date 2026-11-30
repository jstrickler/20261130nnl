from urllib.request import urlopen
import ssl
import certifi

URL = "https://www.github.com/"

context = ssl.create_default_context(cafile=certifi.where())
context.minimum_version = ssl.TLSVersion.TLSv1_2

with urlopen(URL, context=context) as response:
    page_content = response.read().decode()  # convert from bytes to string

link_count = page_content.count('href')

print(f"There are {link_count} links on the github main page")
