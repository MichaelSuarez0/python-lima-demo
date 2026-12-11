# python-lima-demo

Un proyecto de ejemplo que **descarga datos públicos del Perú y los convierte en gráficos y tablas fáciles de leer**.

Además, es una **demo de dos librerías hechas por la comunidad peruana de Python**:

- **[`consulta-amigable`](https://pypi.org/project/consulta-amigable/)**: descarga datos del portal de transparencia del MEF.
- **[`inei-microdatos`](https://github.com/MichaelSuarez0/inei-microdatos)**: descarga encuestas del INEI.

El objetivo es mostrar, con ejemplos reales y sencillos, cómo estas herramientas ahorran trabajo al conseguir datos públicos que normalmente habría que bajar a mano.

Se trabajan dos temas:

1. **Presupuesto de los gobiernos regionales** (fuente: Ministerio de Economía y Finanzas – MEF), usando `consulta-amigable`.
   Responde la pregunta: *¿cuánto dinero que tenían disponible las regiones terminó sin gastarse?*
2. **Encuesta de hogares del INEI (ENAPRES 2023)**, usando `inei-microdatos`.
   Responde dos preguntas: *¿cuántas viviendas tienen luz eléctrica de la red pública?* y *¿cuántas personas dicen que su barrio es patrullado por la policía o el serenazgo?*

> Este repositorio es una demostración pensada para una charla (PyDay Lima). No necesitas ser experto en programación para entenderlo: aquí se explica todo paso a paso.

---

## ¿Qué obtienes si lo ejecutas?

Al final tendrás, dentro de la carpeta `output/`:

| Archivo | Qué muestra |
|---|---|
| `presupuesto_no_ejecutado.xlsx` | Tabla del presupuesto no gastado por año y por región |
| `presupuesto_no_ejecutado.png` | Gráfico con la evolución nacional y el top 10 de regiones |
| `indicadores_2023.xlsx` | Tabla de los dos indicadores del INEI por región |
| `indicadores_enapres_2023.png` | Gráfico comparativo de esos indicadores por región |

---

## Antes de empezar

Solo necesitas:

- **Python 3.12 o superior** instalado.
- **[uv](https://docs.astral.sh/uv/getting-started/installation/)**, una herramienta que instala todo lo necesario con un solo comando (recomendado).
- **Conexión a internet** la primera vez, para descargar los datos.

## Instalación (una sola vez)

```bash
git clone https://github.com/MichaelSuarez0/python-lima-demo.git
cd python-lima-demo

# Instala todo lo necesario
uv sync
```

<details>
<summary>¿Prefieres no usar <code>uv</code>?</summary>

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -e .
```
</details>

> **Importante:** las carpetas `data/` y `output/` no vienen incluidas en el repositorio (son datos que se generan). Al clonar, estarán vacías. El primer paso siempre es descargar los datos, como se explica abajo.

---

## Cómo usarlo

Hay dos partes independientes. Puedes ejecutar solo la que te interese.

### Parte 1: Presupuesto de los gobiernos regionales

**Paso 1 — Descargar los datos**

```bash
uv run extract-mef
```

Esto usa la librería **`consulta-amigable`** para consultar el portal público del MEF y descargar la información de las 25 regiones para los años 2020–2026. Puede tardar varios minutos porque va año por año. El resultado se guarda en `data/gobiernos_regionales.csv`.

**Paso 2 — Ver el análisis**

Abre el archivo `src/python_lima_demo/mef/analysis.ipynb` en Jupyter, VS Code o cualquier editor que abra notebooks. Elige el entorno del proyecto como *kernel* y ejecuta todas las celdas.

El análisis calcula, para cada año y cada región, **cuánto presupuesto quedó sin ejecutar** y lo muestra en una tabla y un gráfico.

### Parte 2: Indicadores del INEI (ENAPRES 2023)

**Paso 1 — Descargar las encuestas**

```bash
uv run extract-inei
```

Esto usa la librería **`inei-microdatos`** para descargar dos módulos de la encuesta ENAPRES 2023 (vivienda y seguridad ciudadana) dentro de `data/`.

**Paso 2 — Ver el análisis**

Abre `src/python_lima_demo/inei/analysis.ipynb` y ejecuta todas las celdas.

El análisis calcula, por región del país, el porcentaje de viviendas con luz eléctrica de la red pública y el porcentaje de personas que reportan patrullaje. Los resultados se comparan con un margen de error del 95 %.

---

## Ejemplo de resultado (presupuesto)

Montos en millones de soles (S/):

| Año | Presupuesto disponible | Gastado | Sin gastar | % sin gastar |
|---|---|---|---|---|
| 2020 | 41 486 | 36 952 | 4 534 | 10.9 % |
| 2021 | 45 274 | 40 839 | 4 435 | 9.8 % |
| 2022 | 50 354 | 44 116 | 6 238 | 12.4 % |
| 2023 | 55 221 | 50 872 | 4 349 | 7.9 % |
| 2024 | 59 572 | 56 551 | 3 021 | 5.1 % |
| 2025 | 61 496 | 59 518 | 1 978 | 3.2 % |
| 2026 | 68 092 | 58 189 | 9 903 | 14.5 % |

**Total acumulado sin ejecutar: alrededor de S/ 34 459 millones.**

> El año 2026 todavía estaba en curso cuando se tomaron los datos, así que su porcentaje no se puede comparar con el de años ya cerrados.

---

## Glosario: ¿qué significa cada palabra?

Estos términos aparecen en las tablas y en el archivo de datos. En palabras simples:

| Palabra | Qué significa |
|---|---|
| **PIA** | El presupuesto con el que se **empieza** el año |
| **PIM** | El presupuesto **actualizado** durante el año (después de cambios y transferencias) |
| **Devengado** | El dinero que **realmente se gastó** |
| **Girado** | El dinero que **ya salió** de la caja para pagar |
| **No ejecutado** | La diferencia entre lo disponible y lo gastado: `PIM − devengado` |
| **Certificación / Compromiso** | Etapas previas del gasto (pasos antes de pagar) |
| **FACTOR** | En las encuestas, un número que indica cuántas personas representa cada entrevistado |

---

## Estructura del proyecto

```
python-lima-demo/
├── data/                              # Datos descargados (se crean al ejecutar)
├── output/                            # Tablas y gráficos generados
├── src/python_lima_demo/
│   ├── config.py                      # Dónde se guardan los archivos
│   ├── io.py                          # Ayudas para guardar Excel e imágenes
│   ├── mef/
│   │   ├── extraction.py              # Descarga los datos del MEF
│   │   └── analysis.ipynb             # Análisis del presupuesto
│   └── inei/
│       ├── extraction.py              # Descarga las encuestas del INEI
│       └── analysis.ipynb             # Análisis de los indicadores
├── PyDay Lima Presentacion.pptx       # Presentación de la charla
├── pyproject.toml                     # Lista de librerías necesarias
└── uv.lock                            # Versiones exactas (resultados reproducibles)
```

---

## Si algo no funciona

- **No aparece ningún dato después de clonar.** Es normal: primero ejecuta `uv run extract-mef` o `uv run extract-inei`.
- **"No se encuentra el comando uv".** Instálalo desde [aquí](https://docs.astral.sh/uv/getting-started/installation/) y vuelve a intentar.
- **La descarga del MEF falla.** El sitio del MEF cambia a veces de estructura. Si eso pasa, la descarga puede necesitar ajustes. Los datos que ya estaban descargados no se pierden.
- **El notebook pide un "kernel".** Selecciona el entorno del proyecto (aparece como `python-lima-demo`) en la esquina superior del editor.

---

## Créditos y uso de los datos

- Este proyecto es una **demo de las librerías [`consulta-amigable`](https://pypi.org/project/consulta-amigable/) e [`inei-microdatos`](https://github.com/MichaelSuarez0/inei-microdatos)**, creadas por la comunidad peruana de Python. Si te sirven, apóyalas dándoles una estrella o contribuyendo.
- Los datos de presupuesto pertenecen al **MEF**, desde su portal público [Consulta Amigable](https://apps5.mef.gob.pe/transparencia_2025/Navegar_7/).
- Los datos de encuestas pertenecen al **INEI**, desde su portal de microdatos.
- Los datos son públicos; revisa las condiciones de cada institución antes de reutilizarlos.

**Autor:** Michael Suárez — [a20180264@pucp.edu.pe](mailto:a20180264@pucp.edu.pe)
