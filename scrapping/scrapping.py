import requests
import json
from bs4 import BeautifulSoup
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data.json')

def scrapping():
  url = "https://www.scrapethissite.com/pages/simple/"
  response = requests.get(url)
  if response.status_code != 200:
    raise Exception("Access failed!")
    
  soup = BeautifulSoup(response.text, "html.parser")
  countries = soup.find_all("div", class_="country")
  country_list = []

  for country in countries:
      countryName = country.find("h3", class_="country-name").text.strip()
      capitalCity = country.find("span", class_="country-capital").text.strip()
      population = country.find("span", class_="country-population").text
      area = country.find("span", class_="country-area").text
      
      # print(f"Country Name: {countryName}\nCapital City: {capitalCity}\nPopulation: {population}\nArea (km^2): {area}\n{'-'*40}")
      
      countryId = len(country_list) + 1
      country_dict = {
        "id" : countryId,
        "Country" : countryName,
        "Capital" : capitalCity,
        "Population" : population,
        "Area" : area
      }
      country_list.append(country_dict)
    
  return country_list

def saveJson(data, filename="data.json"):
  with open(DATA_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)
  print(f"Data saved to '{filename}' successfully!")
  
if __name__ == "__main__":
  print("Scrapping data...")
  scrapped_data = scrapping()
  print("Success!")
  saveJson(scrapped_data)