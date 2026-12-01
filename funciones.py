# -*- coding: utf-8 -*-
# Funciones propias del TFI de Probabilidad y Estadística (Grupo 5, PISA 2025 - América Latina).
# Archivo generado automáticamente desde el notebook (sección "Exportación del proyecto").
import math

import numpy as np
import pandas as pd


# ---------------- Constantes del estudio ----------------
LATAM = ['ARG', 'BRA', 'CHL', 'COL', 'CRI', 'DOM', 'ECU', 'GTM', 'MEX', 'PAN', 'PER', 'PRY', 'SLV', 'URY']
UMBRAL_NIVEL2 = 420.07
COL_X = 'MAT'
COL_W = 'GRADO'
COL_G = 'GENERO'
COL_O = 'LOCALIDAD'
COL_B = 'NIVEL2_MAT'
COL_U = 'CNTSCHID'
NOMBRES = {'ARG': 'Argentina', 'BRA': 'Brasil', 'CHL': 'Chile', 'COL': 'Colombia', 'CRI': 'Costa Rica', 'DOM': 'Rep. Dominicana', 'ECU': 'Ecuador', 'GTM': 'Guatemala', 'MEX': 'México', 'PAN': 'Panamá', 'PER': 'Perú', 'PRY': 'Paraguay', 'SLV': 'El Salvador', 'URY': 'Uruguay'}
DOMINIOS = {'MAT': (0, 1000), 'GRADO_COD': (7, 13), 'GENERO_COD': (0, 1), 'LOC_COD': (1, 6), 'ESCS': (-10, 10)}
FALTANTES_DECLARADOS = {'GRADO_COD': [[95.0, 99.0], [95.0, 95.0], [96.0, 96.0], [97.0, 97.0], [98.0, 98.0], [99.0, 99.0]], 'GENERO_COD': [[95.0, 99.0], [95.0, 95.0], [96.0, 96.0], [97.0, 97.0], [98.0, 98.0], [99.0, 99.0]], 'LOC_COD': [[95.0, 99.0], [95.0, 95.0], [96.0, 96.0], [97.0, 97.0], [98.0, 98.0], [99.0, 99.0]], 'ESCS': [[95.0, 99.0], [95.0, 95.0], [96.0, 96.0], [97.0, 97.0], [98.0, 98.0], [99.0, 99.0]], 'MAT': []}
MAPA_GENERO = {0: 'Mujer', 1: 'Varón'}
ORDEN_G = ['Mujer', 'Varón']
ETIQUETAS_LOC = {1: '1. Aldea o zona rural (menos de 3 mil hab.)', 2: '2. Pueblo pequeño (3 a 15 mil)', 3: '3. Ciudad pequeña (15 a 100 mil)', 4: '4. Ciudad (100 mil a 1 millón)', 5: '5. Gran ciudad (1 a 10 millones)', 6: '6. Megaciudad (más de 10 millones)'}
ORDEN_O = ['1. Aldea o zona rural (menos de 3 mil hab.)', '2. Pueblo pequeño (3 a 15 mil)', '3. Ciudad pequeña (15 a 100 mil)', '4. Ciudad (100 mil a 1 millón)', '5. Gran ciudad (1 a 10 millones)', '6. Megaciudad (más de 10 millones)']
BINS_W = [6, 8, 9, 10, 13]
ETIQ_W = ['8.º o menos', '9.º', '10.º', '11.º o más']
ORDEN_O3 = ['Rural o pueblo (menos de 15 mil)', 'Ciudad (15 mil a 1 millón)', 'Gran ciudad (más de 1 millón)']
MAPA_O3 = {'1. Aldea o zona rural (menos de 3 mil hab.)': 'Rural o pueblo (menos de 15 mil)', '2. Pueblo pequeño (3 a 15 mil)': 'Rural o pueblo (menos de 15 mil)', '3. Ciudad pequeña (15 a 100 mil)': 'Ciudad (15 mil a 1 millón)', '4. Ciudad (100 mil a 1 millón)': 'Ciudad (15 mil a 1 millón)', '5. Gran ciudad (1 a 10 millones)': 'Gran ciudad (más de 1 millón)', '6. Megaciudad (más de 10 millones)': 'Gran ciudad (más de 1 millón)'}


def nombre_pais(cnt):
    return NOMBRES.get(cnt, cnt)


def es_codigo(serie, col):
    '''Máscara booleana: True donde el valor es un código de no respuesta (declarado o fuera de dominio).'''
    s = pd.to_numeric(serie, errors='coerce')
    mascara = pd.Series(False, index=s.index)
    for lo, hi in FALTANTES_DECLARADOS.get(col, []):
        mascara |= s.between(lo, hi)
    lo, hi = DOMINIOS[col]
    return mascara | (s.notna() & ~s.between(lo, hi))


def limpiar_codigos(df):
    '''Convierte en NaN los códigos de no respuesta de las variables con diccionario.'''
    df = df.copy()
    for col in ('GRADO_COD', 'GENERO_COD', 'LOC_COD', 'ESCS', 'MAT'):
        mascara = es_codigo(df[col], col)
        df[col] = pd.to_numeric(df[col], errors='coerce').mask(mascara)
    return df


def tipificar(df):
    '''Crea las variables de los roles con el tipo correcto.'''
    df = df.copy()
    df[COL_G] = pd.Categorical(df['GENERO_COD'].map(MAPA_GENERO), categories=ORDEN_G)
    df[COL_W] = df['GRADO_COD'].round().astype('Int64')
    df[COL_O] = pd.Categorical(df['LOC_COD'].map(ETIQUETAS_LOC), categories=ORDEN_O, ordered=True)
    df[COL_B] = (df[COL_X] >= UMBRAL_NIVEL2).where(df[COL_X].notna()).astype('boolean')
    return df


def preparar(df):
    '''Aplica todos los filtros de la Parte 1 y devuelve (df_pob, registro_de_filtros).'''
    pasos = [('Base completa (todas las economías)', len(df))]
    d = df[df['CNT'].isin(LATAM)]
    pasos.append(('1. Solo países de América Latina', len(d)))
    d = tipificar(limpiar_codigos(d))
    d = d.drop_duplicates().drop_duplicates(subset=['CNT', 'CNTSTUID'])
    pasos.append(('2. Sin filas duplicadas', len(d)))
    d = d[d[COL_X].notna() & d[COL_X].between(0, 1000)]
    pasos.append(('3. X (puntaje) válida y dentro de la escala', len(d)))
    d = d[d[COL_G].notna()]
    pasos.append(('4. G (género) informado', len(d)))
    d = d[d[COL_W].notna()]
    pasos.append(('5. W (grado) informado', len(d)))
    d = d[d[COL_O].notna() & d[COL_U].notna()]
    pasos.append(('6. O (localidad de la escuela) y U informados', len(d)))
    d = d.copy()
    d[COL_B] = d[COL_B].astype(bool)
    d[COL_W] = d[COL_W].astype(int)
    d['PAIS'] = d['CNT'].map(nombre_pais)
    columnas = ['CNT', 'PAIS', COL_U, 'CNTSTUID', COL_X, 'LEC', 'CIE', 'ESCS', COL_W, COL_G, COL_O, COL_B]
    d = d[columnas].reset_index(drop=True)
    registro = pd.DataFrame(pasos, columns=['Paso', 'Filas'])
    registro['Eliminadas'] = (-registro['Filas'].diff()).fillna(0).astype(int)
    return d, registro


def agregar_derivadas(df):
    '''Agrega w_grupo (W en intervalos) y o_3 (O en tres categorías ordenadas).'''
    df = df.copy()
    df['w_grupo'] = pd.cut(df[COL_W], bins=BINS_W, labels=ETIQ_W, ordered=True)
    df['o_3'] = pd.Categorical(df[COL_O].astype(str).map(MAPA_O3), categories=ORDEN_O3, ordered=True)
    return df


def tabla_frecuencias(serie):
    '''Tabla con fi, hi, Fi y Hi respetando el orden de la categoría o de los valores.'''
    fi = serie.value_counts(sort=False).sort_index()
    t = pd.DataFrame({'fi': fi, 'hi': fi / fi.sum()})
    t['Fi'] = t['fi'].cumsum()
    t['Hi'] = t['hi'].cumsum()
    return t


def media(x):
    '''Media aritmética con un bucle.'''
    total, n = 0.0, 0
    for valor in x:
        total += valor
        n += 1
    return total / n


def varianza_pob(x):
    '''Varianza poblacional (divide por N, equivalente a ddof=0).'''
    m = media(x)
    return sum((valor - m) ** 2 for valor in x) / len(x)


def mediana(x):
    '''Mediana: valor central de los datos ordenados (promedio de los dos centrales si N es par).'''
    ordenados = sorted(x)
    n = len(ordenados)
    mitad = n // 2
    return ordenados[mitad] if n % 2 == 1 else (ordenados[mitad - 1] + ordenados[mitad]) / 2


def p_al_menos_uno(N, K, n):
    return 1 - math.comb(N - K, n) / math.comb(N, n)


def bayes(priori, verosimilitud):
    '''Probabilidades a posteriori P(Ei | B) a partir de listas o Series de P(Ei) y P(B | Ei).'''
    pri = [float(v) for v in priori]
    ver = [float(v) for v in verosimilitud]
    assert len(pri) == len(ver), 'priori y verosimilitud deben tener el mismo largo'
    assert math.isclose(sum(pri), 1.0), 'las probabilidades a priori deben sumar 1'
    conjuntas = [a * b for a, b in zip(pri, ver)]
    total = sum(conjuntas)
    posteriori = [c / total for c in conjuntas]
    if isinstance(priori, pd.Series):
        return pd.Series(posteriori, index=priori.index, name='P(Ei | B)')
    return posteriori


def pmf_binomial(k, n, p):
    '''P(Z = k) para Z ~ Binomial(n, p), con math.comb.'''
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def pmf_hipergeometrica(k, N, K, n):
    '''P(X = k) sin reposición: C(K, k)·C(N − K, n − k) / C(N, n).'''
    return math.comb(K, k) * math.comb(N - K, n - k) / math.comb(N, n)


def pmf_poisson(k, lam):
    '''P(Y = k) para Y ~ Poisson(λ), con math.exp y math.factorial.'''
    return math.exp(-lam) * lam ** k / math.factorial(k)

