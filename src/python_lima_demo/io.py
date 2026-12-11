"""Funciones para guardar resultados (Excel y figuras) en OUT_PATH."""

from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

from python_lima_demo.config import OUT_PATH


def guardar_excel(
    hojas: dict[str, pd.DataFrame] | pd.DataFrame,
    nombre: str,
    engine: str = "openpyxl",
) -> Path:
    """Guarda un DataFrame (hoja única) o un dict {hoja: DataFrame} en Excel."""
    if isinstance(hojas, pd.DataFrame):
        hojas = {"Hoja1": hojas}
    OUT_PATH.mkdir(parents=True, exist_ok=True)
    ruta = OUT_PATH / f"{nombre}.xlsx"
    with pd.ExcelWriter(ruta, engine=engine) as xw:
        for hoja, df in hojas.items():
            df.to_excel(xw, sheet_name=hoja[:31], index=False)  # Excel: máx. 31 car.
    return ruta


def guardar_figura(fig: Figure, nombre: str, dpi: int = 150, ext: str = "png") -> Path:
    """Guarda una figura de matplotlib en OUT_PATH."""
    OUT_PATH.mkdir(parents=True, exist_ok=True)
    ruta = OUT_PATH / f"{nombre}.{ext}"
    fig.savefig(ruta, dpi=dpi, bbox_inches="tight")
    return ruta
