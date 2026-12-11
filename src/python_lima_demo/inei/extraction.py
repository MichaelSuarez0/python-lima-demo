"""Descarga de microdatos del INEI con ``inei_microdatos``.
Módulos que se descargan
------------------------
Indicador 1 - Porcentaje de personas que afirman que sus barrios son
patrullados por policía y/o serenazgo
ENAPRES
Códigos P612_1 P612_2 P612_3
    1819  Capítulo 600: Seguridad Ciudadana

Indicador 2 - Porcentaje de viviendas que tienen energía eléctrica
mediante la red pública 24/7
ENAPRES
Códigos P109:
    1815  Capítulo 100: Características de la Vivienda y del Hogar

"""

from inei_microdatos import download_data
from inei_microdatos.catalog import filter_catalog, load_catalog

from python_lima_demo.config import DATA_DIR


def descargar_encuestas_inei():
    catalog = load_catalog()

    encuestas = filter_catalog(
        catalog,
        survey="enapres",
        year_min=2023,
        year_max=2023,
        modules=["1815", "1819"]
    )

    stats = download_data(encuestas, dest=DATA_DIR, layout="{code}.zip")
    print(stats)
    print("destino:", DATA_DIR.resolve())


if __name__ == "__main__":
    descargar_encuestas_inei()
