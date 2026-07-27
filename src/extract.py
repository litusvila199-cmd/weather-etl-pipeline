from logger import logger
import requests
import json
from config import cities



def get_weather(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def save_raw_data(city, data):
    filename = f"data/raw/{city.lower()}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def extract_weather():

    for city, url in cities.items():
        try:

            data = get_weather(url)
            save_raw_data(city, data)
            logger.info(f"{city} guardado.")
        except requests.RequestException as e:
            logger.error(f"Error en {city}: {e}")

                
          