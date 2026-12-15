# Precipitation Station Review – Company Stations vs IDEAM Stations
**Review of station rainfall records and comparison with the nearest stations of the national network (Python)**
**Revisión de registros de precipitación de estaciones y comparación con las estaciones más cercanas de la red nacional (Python)**

---

## 🇬🇧 English

### Overview
Station rainfall records are often used as reference data, but they have gaps, doubtful values and, in some cases, a station of the national network measuring almost the same thing a few kilometres away. This script reviews the precipitation records of a company's stations in five basins and compares each one with the closest **IDEAM** station.

### How it works
**1. Review of the station series**
1. For each basin (Jaguas, San Carlos, Miel I, Sogamoso and Amoya; the San Carlos basin also includes the Calderas stations) and each station in the list, the intraday precipitation file is read.
2. Negative values are removed. The variable `filtro` selects whether no quality filter is applied (`'sin_filtro'`, default) or only the records with quality code 51 are kept (`'con_filtro'`).
3. The series is aggregated to daily totals and plotted.

**2. Comparison with nearby IDEAM stations**
1. Both station networks are projected to a metric coordinate system (EPSG:3116).
2. For each company station, the IDEAM stations within 3 km are searched; if there is more than one, the nearest is used.
3. The IDEAM daily series and the company series (quality code 51 only, daily totals) are restricted to the dates with valid data in both.
4. One figure per station pair is saved with the two time series, the normalized histograms and a scatter plot.

### Repository structure
```
├── src/
│   └── 5_Verifica_estaciones_ISAGEN.py   # station review and comparison
├── requirements.txt
├── .gitignore
└── README.md
```

### Requirements and usage
- Python 3 with the packages in `requirements.txt`.
- Edit the three folders at the top of the script (`ruta_datos`, `ruta_estaciones_isagen`, `ruta_fig`).
- Expected input layout:
  - `ruta_datos/IDEAM_unido/Estaciones_filtro.xlsx` (sheet `estaciones`, columns `Latitud`, `Longitud`, `DEPARTAMENTO`; the station name carries its code in brackets).
  - `ruta_datos/IDEAM_unido/<DEPARTAMENTO>/<department in lower case>_<code>.csv` (daily series, column `Valor`).
  - `ruta_estaciones_isagen/Estaciones_Validacion_PPT.csv` (separator `;`, columns `LON2`, `LAT2`, `Central`, `File_Name`).
  - `ruta_estaciones_isagen/01_ISAGEN/PPT/<File_Name>.csv` (intraday series, columns `Valor` and the quality code).
  - `ruta_fig/3_Est_ISAGEN/2_Interpolados/<filtro>/` and `ruta_fig/3_Est_ISAGEN/0_Cercanas_IDEAM/1_Compara/` must exist; the basin subfolders are created automatically.
- The two analyses are in separate `if True:` blocks; change one to `False` to run only the other.
- Run: `python 5_Verifica_estaciones_ISAGEN.py`

### Output
- `3_Est_ISAGEN/2_Interpolados/<filtro>/<basin>/PPT_<station>_Series_<basin>_<filtro>.png`
- `3_Est_ISAGEN/0_Cercanas_IDEAM/1_Compara/<basin>/PPT_<station>_Series_<basin>.png`

### Data availability
The station lists and the rainfall series are **not included**: they belong to third parties and/or are restricted-use. The expected inputs are described above.

### Notes
- Author: **Juan José Toro Yepes** · juantoro31296@gmail.com

---

## 🇪🇸 Español

### Descripción general
Los registros de precipitación de estaciones se usan con frecuencia como datos de referencia, pero tienen vacíos, valores dudosos y, en algunos casos, una estación de la red nacional que mide casi lo mismo a pocos kilómetros. Este script revisa los registros de precipitación de las estaciones de una empresa en cinco cuencas y compara cada una con la estación **IDEAM** más cercana.

### Cómo funciona
**1. Revisión de las series de las estaciones**
1. Para cada cuenca (Jaguas, San Carlos, Miel I, Sogamoso y Amoya; la cuenca San Carlos incluye también las estaciones de Calderas) y cada estación de la lista, se lee el archivo de precipitación intradiaria.
2. Se eliminan los valores negativos. La variable `filtro` define si no se aplica filtro de calidad (`'sin_filtro'`, por defecto) o si solo se conservan los registros con código de calidad 51 (`'con_filtro'`).
3. La serie se agrega a totales diarios y se grafica.

**2. Comparación con estaciones IDEAM cercanas**
1. Las estaciones de ambas redes se proyectan a un sistema de coordenadas métrico (EPSG:3116).
2. Para cada estación de la empresa se buscan las estaciones IDEAM a menos de 3 km; si hay más de una, se usa la más cercana.
3. La serie diaria de IDEAM y la de la empresa (solo código de calidad 51, totales diarios) se restringen a las fechas con datos válidos en ambas.
4. Se guarda una figura por cada par de estaciones con las dos series de tiempo, los histogramas normalizados y un diagrama de dispersión.

### Estructura del repositorio
```
├── src/
│   └── 5_Verifica_estaciones_ISAGEN.py   # revisión y comparación de estaciones
├── requirements.txt
├── .gitignore
└── README.md
```

### Requisitos y uso
- Python 3 con los paquetes de `requirements.txt`.
- Editar las tres carpetas al inicio del script (`ruta_datos`, `ruta_estaciones_isagen`, `ruta_fig`).
- Organización esperada de las entradas:
  - `ruta_datos/IDEAM_unido/Estaciones_filtro.xlsx` (hoja `estaciones`, columnas `Latitud`, `Longitud`, `DEPARTAMENTO`; el nombre de la estación lleva su código entre corchetes).
  - `ruta_datos/IDEAM_unido/<DEPARTAMENTO>/<departamento en minúsculas>_<código>.csv` (serie diaria, columna `Valor`).
  - `ruta_estaciones_isagen/Estaciones_Validacion_PPT.csv` (separador `;`, columnas `LON2`, `LAT2`, `Central`, `File_Name`).
  - `ruta_estaciones_isagen/01_ISAGEN/PPT/<File_Name>.csv` (serie intradiaria, columnas `Valor` y el código de calidad).
  - `ruta_fig/3_Est_ISAGEN/2_Interpolados/<filtro>/` y `ruta_fig/3_Est_ISAGEN/0_Cercanas_IDEAM/1_Compara/` deben existir; las subcarpetas por cuenca se crean automáticamente.
- Los dos análisis están en bloques `if True:` separados; cambiar uno a `False` para ejecutar solo el otro.
- Ejecutar: `python 5_Verifica_estaciones_ISAGEN.py`

### Resultados
- `3_Est_ISAGEN/2_Interpolados/<filtro>/<cuenca>/PPT_<estación>_Series_<cuenca>_<filtro>.png`
- `3_Est_ISAGEN/0_Cercanas_IDEAM/1_Compara/<cuenca>/PPT_<estación>_Series_<cuenca>.png`

### Disponibilidad de datos
Los listados de estaciones y las series de precipitación **no se incluyen**: son de terceros y/o de uso restringido. Las entradas esperadas están descritas arriba.

### Notas
- Autor: **Juan José Toro Yepes** · juantoro31296@gmail.com
