from logger import logger
from extract import extract_weather
from transform import transform_weather
from load import load_weather

def main():

    logger.info("Iniciando extracción...")
    extract_weather()

    logger.info("Transformando datos...")
    df = transform_weather()

    logger.info("Cargando datos...")
    load_weather(df)

    logger.info("Pipeline finalizado correctamente.")


if __name__ == "__main__":
    main()    