import json
from pathlib import Path

def cargar_ligas():
    archivo = Path("config/ligas.json")
    with archivo.open(encoding="utf-8") as f:
        datos = json.load(f)
    return datos["ligas"]

if __name__ == "__main__":
    ligas = cargar_ligas()

    print("SOUTH AMERICA MANAGER PRESSURE")
    print("=" * 40)

    for liga in ligas:
        print(
            f'{liga["pais"]} - {liga["competicion"]}'
        )

    print("=" * 40)
    print(f"Total de competiciones: {len(ligas)}")
