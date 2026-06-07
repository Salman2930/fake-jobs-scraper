import requests
from bs4 import BeautifulSoup as DS
import re
import pandas as pd

url = 'https://realpython.github.io/fake-jobs/'
r = requests.get(url)
url_data = DS(r.content,'html5lib')
#print(url_data)
soup = url_data.find('div', {'id':'ResultsContainer'}).find_all('div', {'class':'column is-half'})

final_data = []
for datas in soup:
    title = datas.find('div', {'class':'media-content'}).find('h2').text.strip()
    company = datas.find('div', {'class' : 'media-content'}).find('h3').text.strip()
    location = datas.find('div', {'class' : 'content'}).find_all('p')[0].text.strip()
    date = datas.find('div', {'class' : 'content'}).find_all('p')[1].text.strip()
    link = datas.find('footer', {'class' : 'card-footer'}).find_all('a')[1]['href'].strip()
    
    data = {
    'title': title,
    'company': company,
    'location': location,
    'date': date,
    'link': link
    }
    
    final_data.append(data)
df = pd.DataFrame(final_data)
df
print(df.shape)
print(df.head())
df.to_csv("jobs_full_data.csv", index=False)