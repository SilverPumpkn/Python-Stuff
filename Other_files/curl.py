import requests
import re
from bs4 import BeautifulSoup

r = requests.get(f"https://app.letsdefend.io/training/lesson_detail/29-addresses-to-analyze-malware-faster")
soup = BeautifulSoup(r.text, features='html.parser')
# print(soup)
urls = []

for link in soup.findAll('a'):
    data = link.get('href')
    print(data)
