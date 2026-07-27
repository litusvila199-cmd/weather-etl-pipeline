from extract import extract_weather
from transform import transform_weather
from load import load_weather

def main():

    print("Iniciando extracción...")
    extract_weather()

    print("Transformando datos...")
    df = transform_weather()

    ("Cargando datos...")
    load_weather(df)

    print("Pipeline finalizado correctamente.")


if __name__ == "__main__":
    main()    