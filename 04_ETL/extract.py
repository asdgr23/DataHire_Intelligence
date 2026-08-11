import json
import requests

from config import REMOTE_OK_URL, RAW_DATA_PATH
from pathlib import Path

def fetch_remoteok_jobs():
    """
    Descarga las ofertas laborales desde Remote OK.
    """

    headers = {
        "User-Agent": "DataHire Intelligence"
    }

    response = requests.get(REMOTE_OK_URL, headers=headers)

    response.raise_for_status()

    return response.json()


def remove_metadata(data):
    """
    Remote OK devuelve el primer elemento como metadatos.
    Lo eliminamos para quedarnos únicamente con las ofertas.
    """

    if isinstance(data, list):

        if "id" not in data[0]:

            return data[1:]

    return data


def save_raw_json(data):
    """
    Guarda una copia del JSON original en la carpeta data/raw.
    Si la carpeta no existe, la crea automáticamente.
    """

    Path(RAW_DATA_PATH).parent.mkdir(parents=True, exist_ok=True)

    with open(RAW_DATA_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def main():

    print("Descargando ofertas...")

    jobs = fetch_remoteok_jobs()

    jobs = remove_metadata(jobs)

    save_raw_json(jobs)

    print(f"Ofertas descargadas: {len(jobs)}")

    print("JSON guardado correctamente.")


if __name__ == "__main__":
    main()