from consulta_amigable import BTN, ClickBtn, MEFScraper, Rows

from python_lima_demo.config import GOBIERNOS_REGIONALES

YEARS = list(range(2020, 2027))


def descargar_gobiernos_regionales():
    steps = [
        Rows("total"),
        ClickBtn(BTN.NIVEL_GOBIERNO),
        Rows("gobiernos regionales"),
        ClickBtn(BTN.SECTOR),
        Rows("gobiernos regionales"),
        ClickBtn(BTN.DEPARTAMENTO_META),
    ]
    scraper = MEFScraper(steps=steps, backend="pandas").run(YEARS)
    scraper.df.to_csv(GOBIERNOS_REGIONALES, index=False)


if __name__ == "__main__":
    descargar_gobiernos_regionales()
