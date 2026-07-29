from src.logger import logger
import requests
import json
from src.aws.s3 import upload_file
from src.config import cities , s3




def get_weather(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def save_raw_data(city, data):
    filename = f"data/raw/{city.lower()}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    return filename    

def extract_weather():

    for city, url in cities.items():
        try:

            data = get_weather(url)

            file_name = save_raw_data(city, data)

            upload_file(
                file_name,
                s3["BUCKET"],
                f"raw/{city.lower()}.json",
            )

            
            logger.info(f"{city} guardado localmente.")
            logger.info(f"{city} subido correctamente a S3.")

        except requests.RequestException as e:
            logger.error(f"Error al descargar datos de {city}: {e}")

                
          