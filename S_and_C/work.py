import requests
from bs4 import BeautifulSoup

# url='https://www.bbc.co.uk/sport/football'
url='https://www.bbc.co.uk/sport/football/articles/'
response=requests.get(url)

soup=BeautifulSoup(response.text,'lxml')
links=soup.find_all('a')
for i in links:
    print(i.get('href'))
