import requests
import pandas as  pd
from bs4 import BeautifulSoup
response=requests.get("https://www.flipkart.com/search?q=iphone13&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=off&as=off")
#print(response)
soup=BeautifulSoup(response.content,'html.parser')
#print(soup)
names=soup.find_all('div',class_='RG5Slk')
#print(names)
name=[]   
for i in names[0:20]:               
    d=i.get_text()
    name.append(d)
#print(name)

prices=soup.find_all('div',class_='hZ3P6w DeU9vF')
price=[]   
for i in prices[0:20]:               
    d=i.get_text()
    price.append(d)
#print(price)

ratings=soup.find_all('div',class_='MKiFS6')
rate=[]   
for i in ratings[0:20]:               
    d=i.get_text()
    rate.append(d)
#print(rate)


features=soup.find_all('li',class_="DTBslk")
feature=[]   
for i in features[0:20]:               
    d=i.get_text()
    feature.append(d)
#print(feature)


links=soup.find_all('a',class_="k7wcnx")
link=[]   
for i in links[0:20]:               
    d="https://www.flipkart.com"+i['href']
    link.append(d)
#print(link)


images=soup.find_all('img',class_="UCc1lI")
image=[]   
for i in images[0:20]:               
    d=i['src']
    #d=i.div.img['src']
    image.append(d)
#print(image)
df = pd.DataFrame()
#print(df)
data={'Names':name,
      'Prices':price,
      'Ratings':range,
      'Features':feature,
      'Images':image,
      'links':link}
#print(data)
df = pd.DataFrame(data)
#print(df)
df.to_csv("Mobiles_data.csv")