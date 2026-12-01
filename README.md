# TFI — Probabilidad y Estadística con datos reales (Grupo 5)

UTN FR Resistencia · Tecnicatura Universitaria en Programación · Rama: **educación**
**Integrantes (Grupo 5):** Matias Krummel (31237), Ignacio Arturo Grossetti (30363), Elias López (31297), Matias Insaurralde (31902).

## Ficha de la base

| Campo | Contenido |
|---|---|
| Nombre | PISA 2025 Database — Student Questionnaire + School Questionnaire |
| Fuente | OCDE, Programme for International Student Assessment — https://www.oecd.org/en/about/programmes/pisa/pisa-data.html (archivos descargados de https://webfs.oecd.org/pisa2022/index.html) |
| Licencia | Datos públicos de la OCDE, uso académico citando la fuente (términos y condiciones de la OCDE) |
| Fecha de descarga | 2026-11-11 |
| Unidad de análisis | Estudiante de 15 años evaluado en PISA 2025 |
| Filas × columnas (archivo original de estudiantes) | 755721 × 885 |
| Población de estudio `df_pob` | 105651 estudiantes de 12 países de América Latina × 14 columnas |

### Roles

| Rol | Variable | Tipo | Descripción |
|---|---|---|---|
| X | `MAT` | Cuantitativa continua | Puntaje en Matemáticas (promedio de PV1MATH–PV10MATH), puntos PISA |
| W | `GRADO` | Cuantitativa discreta | Grado escolar que cursa (`ST001D01T`) |
| G | `GENERO` | Cualitativa nominal (2 cat.) | Mujer / Varón (`MALE`) |
| O | `LOCALIDAD` → `o_3` | Cualitativa ordinal (6 → 3 cat.) | Tamaño de la localidad de la escuela (`SC001Q01TA`) |
| B | `NIVEL2_MAT` | Evento binario | Alcanza el Nivel 2 de Matemáticas (MAT ≥ 420.07); p = 0.2492 |
| U | `CNTSCHID` | Unidad de agrupamiento | Escuela (3892 escuelas) |

### Pregunta de interés sobre B
¿Qué probabilidad tiene un estudiante latinoamericano de 15 años de alcanzar el nivel mínimo de competencia en Matemáticas, cómo cambia
según su género, el tamaño de la localidad de su escuela y el año que cursa, y qué modelo describe la cantidad de estudiantes que lo
alcanzan en cada escuela?

## Semilla
`SEMILLA = 31237` (número de legajo de un integrante). Toda extracción aleatoria usa `np.random.default_rng(SEMILLA)`.

## Cómo ejecutar
1. Abrir `notebooks/tfi_legajo_31237.ipynb` en Google Colab (o Jupyter con Python ≥ 3.10).
   Versión en Colab: https://colab.research.google.com/drive/1lkw1zRSYq3kxe0aOAyiTZ3bzb_TOdOqD?usp=sharing
2. `pip install -r requirements.txt` (en Colab se instala solo lo que falta).
3. *Entorno de ejecución → Reiniciar y ejecutar todo*. El notebook descarga los `.sav` de PISA 2025 (~2,2 GB) desde la copia del grupo en
   Google Drive (compartida con enlace público; los originales se descargaron de la OCDE) y genera `datos/`, `figuras/`,
   `tablas/`, `funciones.py`, `requirements.txt` y este `README.md`.

## Estructura
- `datos/df_pob.csv` — población limpia · `datos/parametros.json` — parámetros poblacionales · `datos/fuente_base_original.md` — enlace a la base
- `figuras/` — gráficos del informe (F01–F07) y auxiliares (F00)
- `tablas/` — tablas del informe (T1–T8) en `.csv` y `.tex`
- `funciones.py` — funciones propias de las Partes 1 a 5
- `notebooks/` — notebook del TFI · `tfi_legajo_31237.pdf` — notebook exportado a PDF
- `informe/` — informe final en PDF (LaTeX) y su fuente `.tex`

Figuras del informe: F01_histograma_X, F02_boxplot_X_por_G, F03_convergencia_LGN, F04_arbol_bayes, F05_pmf_cdf_Y, F06_poisson_empirica, F07_simulacion_modelos
Tablas del informe: T1_calidad_datos, T2_medidas_X_W, T3_o3_por_G, T4_contingencia_G_B, T5_probabilidades_exactas_simuladas, T6_tabla_bayes, T7_binomial_vs_hipergeometrica, T8_poisson_observado_esperado
