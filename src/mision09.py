# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.3
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Misión 9 — Tu propio análisis
#
# Cuaderno de la misión 9 de *Ciencia de Datos para futuros científicos*.
#
# **La regla de oro: predice antes de ejecutar.** Antes de lanzar cada celda, apuesta qué va a salir. Las salidas esperadas están plegadas bajo *Salida esperada*: ábrelas **después**, para comprobar si acertaste.
#
# ¿Te atascas? Las pistas de esta misión están en el apéndice *Pistas y soluciones* del libro.

# %%
# preparacion del cuaderno: datos y ficheros de practica
import urllib.request, pandas as pd

URL = "https://raw.githubusercontent.com/mmunozpl/PythonCienciaDeDatosSTEM/main/data/musica.csv"
urllib.request.urlretrieve(URL, "musica.csv")

# dos ficheros que algunas misiones leen para ensenar a leer mal:
# uno con punto y coma, otro guardado en latin-1 (el del mojibake)
base = pd.read_csv("musica.csv", nrows=5)
base.to_csv("europeo.csv", sep=";", index=False)
base.to_csv("generos.csv", index=False, encoding="latin-1")

print("listo:", len(pd.read_csv("musica.csv")), "canciones")

# %% [markdown]
# ## El encargo

# %% [markdown]
# Hasta aquí, la música te ha llevado de la mano. Te dio la primera pregunta
# —«¿de qué está hecha una canción por dentro?»—, te sirvió el catálogo ya
# descargado y te acompañó misión a misión: aprendiste a **traer** un fichero
# a tu cuaderno, a **interrogarlo** con pandas, a **cazar** sus datos
# rotos, a **dibujarlo** en una figura, a **medir** sin engañarte, a
# **adivinar** el género por el sonido y a **proteger** tu propia huella
# de escucha. Ocho misiones, ocho insignias. Ya no eres quien abrió el primer
# cuaderno sin saber qué era una variable.

# %% [markdown]
# ## La herramienta: el método

# %% [markdown]
# En las misiones anteriores, la herramienta de cada capítulo era una técnica nueva:
# pandas, un tipo de figura, un modelo. Aquí la herramienta no es nueva —es
# **todas a la vez**, ordenadas—. Cuanto has aprendido, misión a misión, era
# en realidad un solo método partido en trozos. Ha llegado el momento de verlo
# entero. Grábatelo, porque es el esqueleto de cualquier análisis de datos del
# mundo, del tuyo de mañana y del de un científico con un telescopio:

# %% [markdown]
# [title=Para saber más: este método no es solo para datos]
# Mira otra vez los siete pasos y cámbiales el nombre: preguntar, observar,
# descartar cuanto no encaja, representar, comparar con cuidado, predecir,
# responsabilizarte. Es el **método científico** de toda la vida, el mismo que
# usa quien estudia estrellas, virus o volcanes. Por eso este libro se llama «para
# futuros científicos»: no estás aprendiendo a manejar una biblioteca de Python,
# estás aprendiendo a pensar como quien saca verdades del mundo midiéndolo. Python
# es solo el idioma en el que se lo cuentas a la máquina.

# %% [markdown]
# ### Elegir una buena pregunta

# %% [markdown]
# Todo empieza aquí, y es lo más difícil —más que cualquier línea de código—.
# Una buena pregunta de datos no es cualquier curiosidad: tiene cuatro propiedades,
# y si le falta una, el proyecto se atasca. Una buena pregunta es:

# %% [markdown]
# ### Dónde vive el dato abierto

# %% [markdown]
# Tienes la pregunta; ahora hace falta el dato. Y aquí está la maravilla de vivir en
# 2026: hay montañas de datos **abiertos** —publicados gratis, para que
# cualquiera los mire— esperando a que alguien les haga una pregunta. Puede que
# esa persona seas tú. Estos son los sitios donde buscar:

# %% [markdown]
# [title=Para saber más: cuando el dato no es un CSV]
# No todo llega en `CSV`. A veces el dato vive detrás de una *API*: una
# puerta por la que tu programa *pide* los datos y un servidor se los manda,
# normalmente en un formato llamado `JSON` (parecido a un diccionario de
# Python anidado). Otras veces está en una hoja de cálculo (`.xlsx`) o
# repartido por una página web. Pandas sabe leer casi todo —`read_csv`,
# `read_json`, `read_excel`—, y para lo demás está el capítulo del
# volumen adulto sobre entrada y salida de datos. Para tu primer proyecto, quédate
# en el `CSV`: es el idioma común de los datos abiertos, y con él te sobra.

# %% [markdown]
# ### El contrato con tus datos

# %% [markdown]
# Antes de fiarte de una sola cifra, hazle a tu dataset cinco preguntas. Es un
# **contrato**: hasta que no te las responda, no te crees nada de cuanto diga.
# Un analista que se salta esto acaba defendiendo un número falso con toda la
# seguridad del mundo, que es la peor forma de equivocarse.

# %% [markdown]
# ## La campaña, de cero a figura

# %% [markdown]
# Rompamos el cascarón. Se acabó el catálogo que yo te servía: para este ejemplo
# trabajado he cogido otra cosa —una **biblioteca de Spotify**, la de alguien
# con un gusto muy marcado, que bien podría ser la tuya—. Y una pregunta que
# cualquiera que use Spotify se ha hecho alguna vez:

# %% [markdown]
# ### Traer: el dato entra al cuaderno

# %% [markdown]
# Esta es la única celda rara de todo el capítulo, y puedes copiarla sin entenderla
# del todo. Coge del catálogo cien canciones de cinco géneros —muchas de reggaeton
# y pop, algunas de rock, salsa y classical— y, al final, les mete **tres
# averías a propósito** —de las que trae cualquier fichero exportado de verdad—.
# La semilla `42` garantiza que a ti te salgan las mismas canciones que aquí.

# %%
import numpy as np
import pandas as pd

# el catalogo que usaste toda la campana; subelo a colab
catalogo = pd.read_csv("musica.csv")

# --- fabricamos una biblioteca de mentira, pero realista ---
# cogemos canciones de verdad, con una semilla fija, como las
# elegiria alguien muy de reggaeton y pop
rng = np.random.default_rng(42)
receta = {"reggaeton": 30, "pop": 25, "rock": 20,
          "salsa": 15, "classical": 10}

trozos = []
for genero, cuantas in receta.items():
    del_genero = catalogo[catalogo["track_genre"] == genero]
    trozos.append(del_genero.sample(n=cuantas, random_state=rng))
mi_musica = pd.concat(trozos, ignore_index=True)

# y le metemos, aposta, tres canciones rotas tipicas de un export
mi_musica.loc[40, "duration_ms"] = 0    # una que dura 0 ms
mi_musica.loc[80, "tempo"] = 0          # tempo imposible: 0 bpm
mi_musica.loc[95, "energy"] = np.nan    # un hueco

print("Filas y columnas:", mi_musica.shape)
print(mi_musica[["track_name", "track_genre", "danceability",
                 "energy", "valence"]].head())

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Filas y columnas: (100, 10)
#     track_name track_genre  danceability  energy  valence
# 0  Moscow Mule   reggaeton         0.804   0.674    0.292
# 1   Dos Mil 16   reggaeton         0.817   0.670    0.495
# 2        Caile   reggaeton         0.704   0.756    0.461
# 3   La Bachata   reggaeton         0.835   0.679    0.850
# 4   Los Cachos   reggaeton         0.774   0.730    0.421
# ```
#
# </details>

# %% [markdown]
# Ya tienes tu biblioteca dentro del cuaderno: un `DataFrame`
# —la tabla de pandas— de **100 filas** (cien canciones) y **10
# columnas** (el nombre, el artista, el género y siete rasgos de sonido). El
# `.head()` te enseña las cinco primeras: puro reggaeton, con bailabilidades
# altas (0,80, 0,82). Tiene buena pinta. Pero «tiene buena pinta» no es «está
# bien»: las cinco primeras filas nunca cuentan toda la historia. Toca interrogar.

# %% [markdown]
# [title=Para saber más: qué es una semilla]
# El azar de un ordenador es un *falso* azar: una receta que escupe números que
# *parecen* aleatorios pero salen de una fórmula. La **semilla** es el
# número con el que arranca esa receta. Con la misma semilla, la misma tirada: por
# eso `np.random.default_rng(42)` muestrea a ti, en tu Colab, exactamente
# las mismas canciones que a mí —y por eso te salen mis mismas cifras—. Cambia el
# 42 por cualquier otro número y tendrás otra biblioteca, igual de válida pero
# distinta. Fijar la semilla convierte un experimento con azar en algo
# **reproducible**: la casualidad, domada y repetible a voluntad.

# %% [markdown]
# [title=Para saber más: cómo sería con datos de verdad]
# En tu proyecto, la celda de arriba se reduce a una línea. Exporta tu biblioteca (o
# una lista) a un `CSV`, súbelo a Colab con el botón de la carpeta y:

# %%
mi_musica = pd.read_csv("mi_biblioteca.csv")

# %% [markdown]
# Y si aún no puedes exportar tus rasgos, hay un atajo honesto: coge el propio
# catálogo `musica.csv` y **fíltralo** a tus géneros y artistas
# favoritos —esa es tu forma de mirarte en el catálogo—. El resto del capítulo
# funciona igual, letra por letra. Lo único que cambia es de dónde sale la tabla;
# cuanto le haces, no.

# %% [markdown]
# ### Interrogar: la primera conversación

# %% [markdown]
# Nada más traer un dato, hazle la pregunta que lo resume de un golpe:
# `.describe()`. Devuelve, para cada columna de números, sus estadísticos
# básicos —cuántos hay, la media, la desviación, el mínimo y el máximo, y los
# cuartiles—. Es lo primero que mira un analista, siempre, porque delata lo raro
# en una sola ojeada.

# %%
rasgos = ["danceability", "energy", "tempo", "duration_ms"]
print(mi_musica[rasgos].describe().round(2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
#        danceability  energy   tempo  duration_ms
# count        100.00   99.00  100.00       100.00
# mean           0.64    0.64  121.50    223732.68
# std            0.18    0.22   33.69     57842.87
# min            0.14    0.00    0.00         0.00
# 25%            0.53    0.55   97.79    184571.50
# 50%            0.66    0.69  116.98    224530.50
# 75%            0.78    0.79  139.99    252656.00
# max            0.91    0.96  199.89    439120.00
# ```
#
# </details>

# %% [markdown]
# Léelo con ojo de detective, porque aquí hay tres pistas de que algo
# huele mal. Primera: `count` vale **99** en `energy`, pero la
# tabla tenía 100 filas —falta un dato, hay un hueco—. Segunda: el `min`
# de `tempo` es **0**. ¿Una canción a cero pulsaciones por minuto? No
# existe: eso es el marcador de «no medí el tempo» disfrazado de número. Tercera: el
# `min` de `duration_ms` es **0**\, —una canción que dura cero
# milisegundos, o sea, que no suena—. (Y de paso: esos números gigantes de la
# duración no son un error, es que están en *milisegundos*; el contrato ya te
# avisó.)

# %% [markdown]
# [title=Para saber más: la media y la mediana, cara a cara]
# Compara la `mean` (0,64) de la bailabilidad con su `50\,%` —la
# **mediana**, el valor de en medio— (0,66). Casi iguales: buena señal, quiere
# decir que no hay basura gorda tirando de la media hacia un lado. Cuando esas dos
# cifras se *separan* mucho es cuando debes sospechar: significa que algún
# puñado de valores extremos (o de basura) está arrastrando la media, mientras la
# mediana, que solo mira quién está en el centro, aguanta firme. Por eso el
# `.describe()` te da las dos, para que las compares de un vistazo.

# %% [markdown]
# ### Caza lo roto: limpiar

# %% [markdown]
# Sabes qué buscar: una duración de 0, un tempo de 0 y un hueco. Vamos a cazarlos en
# dos gestos. Primero, los imposibles: ni una canción dura 0 ms ni suena a 0 bpm, así
# que todo eso es un «no me lo creo» lo convertimos en hueco de verdad
# (`NaN`, el «nada» de pandas). Y segundo, ya con toda la basura marcada como
# hueco (los dos ceros y la energía que faltaba), la tiramos de un golpe con
# `.dropna()`.

# %%
# 0 ms y 0 bpm son imposibles: no son datos, son averias
mi_musica.loc[mi_musica["duration_ms"] <= 0, "duration_ms"] = np.nan
mi_musica.loc[mi_musica["tempo"] <= 0, "tempo"] = np.nan

rotas = mi_musica.isna().any(axis=1).sum()
print("Canciones con algo roto:", rotas)

limpio = mi_musica.dropna().copy()
print("Canciones que quedan:", len(limpio), "de", len(mi_musica))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Canciones con algo roto: 3
# Canciones que quedan: 97 de 100
# ```
#
# </details>

# %% [markdown]
# Ahí está el recuento de tu limpieza, y es justo el que esperábamos: tres
# averías (la duración a cero, el tempo a cero y el hueco de energía) marcadas como
# `NaN`, y **97 canciones buenas** de las 100. Has perdido tres de cien
# —un 3\,%—, un precio ridículo por quitarte de encima cifras que habrían
# envenenado cada cuenta posterior. Fíjate en el `.copy()` del final: le pide
# a pandas una tabla nueva e independiente, para no andar pisando la original —una
# buena costumbre que evita errores sutiles—.

# %% [markdown]
# [title=Para saber más: tirar no es la única salida]
# Aquí hemos *tirado* las tres canciones rotas, y con tres sobre 97 es lo más
# limpio. Pero a veces no puedes permitirte perder filas —quizá tu biblioteca es
# pequeña, o cada canción cuenta—. Entonces se **rellena** en vez de tirar: a
# la energía que falta se le pone, por ejemplo, la mediana de su género
# (`.fillna()` con el valor típico de las canciones parecidas). No es hacer
# trampa si lo cuentas: es una estimación honesta de un hueco, marcada como tal.
# Tirar o rellenar es una decisión tuya, y como toda decisión de análisis, se
# *escribe* para que otro sepa qué hiciste y por qué.

# %% [markdown]
# ### Interrogar otra vez: ahora sí

# %% [markdown]
# Con el dato limpio, las preguntas ya no mienten. Repite el `.describe()` y
# compara con el de antes:

# %%
print(limpio[rasgos].describe().round(2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
#        danceability  energy   tempo  duration_ms
# count         97.00   97.00   97.00        97.00
# mean           0.64    0.64  123.09    226309.02
# std            0.18    0.22   31.72     52384.51
# min            0.14    0.00   58.30    111442.00
# 25%            0.53    0.55   99.97    187146.00
# 50%            0.66    0.69  117.40    226088.00
# 75%            0.79    0.78  139.99    252346.00
# max            0.91    0.96  199.89    439120.00
# ```
#
# </details>

# %% [markdown]
# Otro mundo. Ahora todo cuadra: el tempo va de un mínimo sensato de
# **58** pulsaciones a un máximo de **200**, y la duración más corta ya son
# **111\,442** ms (poco menos de dos minutos), no cero. Este sí es el retrato de
# una biblioteca de verdad. Ahora, preguntas concretas. ¿Cuál es la canción más
# bailable de tu biblioteca, y la menos?

# %%
mas = limpio.loc[limpio["danceability"].idxmax()]
menos = limpio.loc[limpio["danceability"].idxmin()]
print("Mas bailable: ", mas["track_name"], "->", mas["danceability"])
print("Menos bailable:", menos["track_genre"], "->",
      menos["danceability"])

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Mas bailable:  Me Porto Bonito -> 0.911
# Menos bailable: classical -> 0.136
# ```
#
# </details>

# %% [markdown]
# `.idxmax()` te da la *posición* de la fila con el valor más
# alto, y `.loc[...]` la trae entera; así no solo sabes *cuánto* fue el
# récord, sino *qué canción* lo tiene. La más bailable es «Me Porto Bonito», un
# reggaeton de manual (0,91 de bailabilidad); la menos, una pieza de `classical`
# (0,14), como manda el sentido común —nadie perrea a Tchaikovsky—. El dato
# empieza a contar cosas que no te habías parado a pensar.

# %%
print(limpio["track_genre"].value_counts())

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# track_genre
# reggaeton    30
# pop          24
# rock         20
# salsa        14
# classical     9
# Name: count, dtype: int64
# ```
#
# </details>

# %% [markdown]
# Tu biblioteca no está equilibrada, y eso ya es un hallazgo: el reggaeton
# manda con 30 canciones de 97 —casi un tercio de todo—, y el classical apenas
# asoma con 9 (perdió una en la limpieza). Esta cuenta de treinta segundos evita el
# error clásico de sacar conclusiones «de tu música» cuando en realidad hablas casi
# solo de reggaeton. Ahora agrupamos con `.groupby()` —la herramienta reina
# de pandas— y pedimos la bailabilidad media de cada género: «júntame las canciones
# por género y dame su media».

# %%
print(limpio.groupby("track_genre")["danceability"].mean()
      .round(2).sort_values(ascending=False))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# track_genre
# reggaeton    0.77
# salsa        0.69
# rock         0.60
# pop          0.58
# classical    0.33
# Name: danceability, dtype: float64
# ```
#
# </details>

# %% [markdown]
# Ahí tienes la firma bailable de tu gusto, género a género: el reggaeton
# en la cima (0,77), la salsa pisándole los talones, y el classical hundido en 0,33
# —la música de fondo no está hecha para bailar—. Es una tabla preciosa\
# pero es una tabla, y cinco números todavía cuestan de sentir. Vamos a hacer aquello
# que mejor cuenta una forma: un dibujo.

# %% [markdown]
# ### Ver: dale forma a tu gusto

# %% [markdown]
# Aquí llega la primera victoria que se enseña: la figura. Con
# `matplotlib` —la caja de pinturas de Python— vamos a dibujar dos. Y
# ojo a una diferencia con las misiones del volumen adulto: tu música **no
# tiene fechas**, no hay una línea de tiempo que seguir. Así que la primera figura no
# es una serie: es una **nube**. Cada punto, una canción, colocada por su
# energía y su bailabilidad.

# %%
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.scatter(limpio["energy"], limpio["danceability"],
           color="#0072B2", alpha=0.6)
ax.set_xlabel("energia")
ax.set_ylabel("bailabilidad")
fig.tight_layout()
fig.savefig("mis09_dispersion.pdf")

# %% [markdown]
# figure[htbp]
#  
#  mis09_dispersion
#  Cada punto es una canción de tu biblioteca,
#  colocada por su energía (horizontal) y su bailabilidad (vertical). Sin ninguna
#  orden extra, tu gusto dibuja su forma: una nube alta y a la derecha —música
#  con energía y para moverse— con una cola baja a la izquierda, la de las
#  piezas tranquilas. La figura cuenta en un vistazo cuanto 97 filas escondían.
#  
# figure

# %%
rasgos3 = ["danceability", "energy", "valence"]
tabla = limpio.groupby("track_genre")[rasgos3].mean()
tabla = tabla.sort_values("danceability", ascending=False)

fig, ax = plt.subplots(figsize=(6.4, 3.2))
mapa = ax.imshow(tabla.values, cmap="magma", vmin=0, vmax=1,
                 aspect="auto")
ax.set_xticks(range(3))
ax.set_xticklabels(["bailable", "energia", "alegria"])
ax.set_yticks(range(len(tabla)))
ax.set_yticklabels(tabla.index)
fig.colorbar(mapa, ax=ax, label="valor medio (0 a 1)")
fig.tight_layout()
fig.savefig("mis09_mapacalor.pdf")

# %% [markdown]
# figure[htbp]
#  
#  mis09_mapacalor
#  La media de cada rasgo (columnas) en cada
#  género (filas): cuanto más claro, más alto el valor. De un vistazo se lee la
#  firma de cada estilo: el reggaeton, encendido en bailabilidad; la salsa,
#  disparada en alegría; el classical, apagado en todo. Es la misma tabla de
#  números de antes, pero ahora se *siente*.
#  
# figure

# %% [markdown]
# ### Contar y dibujar: las canciones de fiesta

# %% [markdown]
# Preguntar no es solo pedir medias: muchas veces la pregunta que más golpea es un
# conteo. «¿Cuántas canciones *de fiesta pura* tengo de cada género?» El truco
# es bonito: creas una columna de verdadero/falso —¿pasa esa canción de 0,7 de
# bailabilidad?— y la sumas por género. En pandas, sumar una columna de
# `True` y `False` cuenta los verdaderos, porque por dentro
# `True` vale 1 y `False` vale 0.

# %%
limpio["muy_bailable"] = limpio["danceability"] > 0.7
por_genero = limpio.groupby("track_genre")["muy_bailable"].sum()
print(por_genero.sort_values(ascending=False))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# track_genre
# reggaeton    23
# salsa         7
# pop           7
# rock          5
# classical     0
# Name: muy_bailable, dtype: int64
# ```
#
# </details>

# %% [markdown]
# Léelo despacio: 23 de tus 30 reggaetones cruzan la raya de «fiesta
# pura»\ y el classical, **cero**. Dibújalo y salta a la vista:

# %%
por_genero = por_genero.sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.bar(por_genero.index, por_genero.values, color="#D55E00")
ax.set_xlabel("genero")
ax.set_ylabel("canciones muy bailables (> 0.7)")
fig.tight_layout()
fig.savefig("mis09_generos.pdf")

# %% [markdown]
# figure[htbp]
#  
#  mis09_generos
#  Cuántas canciones pasan de 0,7 de
#  bailabilidad en cada género. El reggaeton arrasa (23); el classical no tiene
#  ninguna. Es la misma firma bailable de antes, vista con otros ojos: no como una
#  media alta, sino como montones de canciones que, una a una, son para moverse.
#  
# figure

# %% [markdown]
# ### Medir sin engañarte: reggaeton contra classical

# %% [markdown]
# La figura grita que el reggaeton es más bailable que el classical. Pero «se ve
# mucho» no es una medida; un analista lo **cuantifica**, y —esto separa
# a un profesional de un aficionado— le pone un **margen**. Comparemos
# las dos:

# %%
regg = limpio[limpio["track_genre"] == "reggaeton"]["danceability"]
clas = limpio[limpio["track_genre"] == "classical"]["danceability"]

def margen(s):
    return 1.96 * s.std() / np.sqrt(len(s))

print("Reggaeton:", round(regg.mean(), 2), " desv",
      round(regg.std(), 2), " n", len(regg))
print("Classical:", round(clas.mean(), 2), " desv",
      round(clas.std(), 2), " n", len(clas))
dif = regg.mean() - clas.mean()
m = margen(regg) + margen(clas)
print("Diferencia:", round(dif, 2), " margen aprox +/-", round(m, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Reggaeton: 0.77  desv 0.08  n 30
# Classical: 0.33  desv 0.18  n 9
# Diferencia: 0.45  margen aprox +/- 0.15
# ```
#
# </details>

# %% [markdown]
# El reggaeton marca **0,77** de bailabilidad media; el classical,
# **0,33**. La diferencia es de **0,45**. Y ahora la parte que casi nadie
# hace: ese **margen de 0,15**. Significa que, con estos datos, la
# diferencia real anda por 0,45 arriba o abajo de 0,15. Como la diferencia (0,45) es
# *tres veces* mayor que su margen (0,15), la conclusión es sólida: no es
# casualidad, tu reggaeton es de verdad mucho más bailable que tu classical. Aquí la
# respuesta era obvia, pero el hábito —medir la diferencia *y* su margen— es
# el que te salvará el día que compares dos cosas parecidas, donde el ojo se engaña y
# solo el margen dice la verdad.

# %%
print("Mi biblioteca:", round(limpio["danceability"].mean(), 2),
      " catalogo:", round(catalogo["danceability"].mean(), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Mi biblioteca: 0.64  catalogo: 0.58
# ```
#
# </details>

# %% [markdown]
# Tu música es algo más bailable que la media del catálogo (0,64 frente a
# 0,58). Poco, pero es tu firma: escuchas más para moverte que el oyente medio.

# %%
fig, ax = plt.subplots(figsize=(6.4, 3.2))
bins = np.arange(0, 1.05, 0.1)
ax.hist(clas, bins=bins, color="#0072B2", alpha=0.7,
        label="classical")
ax.hist(regg, bins=bins, color="#D55E00", alpha=0.7,
        label="reggaeton")
ax.set_xlabel("bailabilidad")
ax.set_ylabel("numero de canciones")
ax.legend()
fig.tight_layout()
fig.savefig("mis09_comparacion.pdf")

# %% [markdown]
# figure[htbp]
#  
#  mis09_comparacion
#  Cuántas canciones caen en cada bailabilidad,
#  en classical (azul) y en reggaeton (naranja). Las dos montañas casi no se
#  tocan: por eso la diferencia de 0,45 es tan fiable. Cuando dos grupos se
#  separan así de limpio, la comparación no admite discusión.
#  
# figure

# %% [markdown]
# [title=Para saber más: de dónde sale ese ]
# El margen sale de una idea sencilla: si solo tienes 9 canciones de classical, tu
# media no es *la* media del classical para siempre, sino una estimación con su
# incertidumbre. Cuantas más midas y menos varíen entre sí, más te puedes fiar. La
# fórmula que usamos, 1,96 s / n, dice justo eso: el margen
# *crece* con la variación s y *mengua* con la raíz del número de datos
# n —por eso el classical, con solo 9 canciones y mucha dispersión, tiene un
# margen más ancho que el reggaeton—. El 1,96 es el número mágico del «95 de
# cada 100 veces». No hace falta que lo memorices; sí que recuerdes la idea:
# **una media sin su margen es media verdad**.

# %% [markdown]
# ### El otro filo del margen: cuando no puedes concluir

# %% [markdown]
# Con el reggaeton contra el classical, el margen solo confirmaba lo evidente. Su
# verdadero valor aparece cuando la respuesta *no* salta a la vista —y ahí es
# donde casi todo el mundo mete la pata—. Pregunta fina: ¿es tu pop más bailable
# que tu rock? En la nube no se distingue. Midámoslo, cada uno con su margen:

# %%
pop = limpio[limpio["track_genre"] == "pop"]["danceability"]
rock = limpio[limpio["track_genre"] == "rock"]["danceability"]
print("Pop: ", round(pop.mean(), 2), " margen +/-",
      round(margen(pop), 2))
print("Rock:", round(rock.mean(), 2), " margen +/-",
      round(margen(rock), 2))
dif = pop.mean() - rock.mean()
print("Diferencia:", round(dif, 2), " margen aprox +/-",
      round(margen(pop) + margen(rock), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Pop:  0.58  margen +/- 0.06
# Rock: 0.6  margen +/- 0.06
# Diferencia: -0.02  margen aprox +/- 0.12
# ```
#
# </details>

# %% [markdown]
# Aquí está la lección más importante del capítulo, así que subráyala: la
# diferencia es **0,02** (y encima con el signo «al revés», el rock sale un pelo
# por encima), pero el margen es **0,12** —seis veces más grande que la propia
# diferencia—. ¿Qué significa? Que **no puedes concluir** que un género sea
# más bailable que el otro. El vaivén del azar es mayor que la diferencia que crees
# ver; con este dato, tu pop y tu rock son *indistinguibles* en bailabilidad. La
# respuesta honesta a «¿cuál es más bailable?» es «no lo sé, y mi dato no da para
# saberlo».

# %% [markdown]
# ### Cuando esperabas un patrón y no está

# %% [markdown]
# Un último gesto de medir, y de los que más carácter forman. A veces tienes una
# corazonada razonable —«las canciones explícitas serán las más de fiesta, las más
# bailables»— y quieres comprobarla. Separamos las que van marcadas como
# explícitas de las que no y comparamos su bailabilidad:

# %%
explicitas = limpio[limpio["explicit"]]["danceability"]
normales = limpio[~limpio["explicit"]]["danceability"]
print("Explicitas:  ", round(explicitas.mean(), 2), " margen +/-",
      round(margen(explicitas), 2), " n", len(explicitas))
print("No explicitas:", round(normales.mean(), 2), " margen +/-",
      round(margen(normales), 2), " n", len(normales))
dif = explicitas.mean() - normales.mean()
print("Diferencia:", round(dif, 2), " margen aprox +/-",
      round(margen(explicitas) + margen(normales), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Explicitas:   0.71  margen +/- 0.08  n 16
# No explicitas: 0.62  margen +/- 0.04  n 81
# Diferencia: 0.08  margen aprox +/- 0.11
# ```
#
# </details>

# %% [markdown]
# Casi nada. La diferencia es de **0,08**, dentro de un margen de
# **0,11** —más ancho que la propia diferencia—. Traducido: con estos datos
# **no puedes afirmar** que tus canciones explícitas sean más bailables. Parece
# que apuntan hacia arriba (0,71 frente a 0,62), pero solo tienes 16 explícitas y el
# azar cabe entero en ese hueco. Tu corazonada, por razonable que sonara, no está
# *demostrada* en los datos.

# %% [markdown]
# ### Predecir: ¿adivino la alegría por el sonido?

# %% [markdown]
# La pregunta gorda, la que da nombre al proyecto. ¿Se puede *adivinar* un rasgo
# de una canción a partir de otro? Corazonada: cuanto más bailable es una canción,
# más alegre suena (la `valence`, ese rasgo de 0 a 1 que mide cómo de positiva
# es). Un modelo de predicción convierte esa corazonada en un número y en una recta.
# El más sencillo del mundo —y de los más útiles— es la **recta de
# tendencia**: trazar la línea que mejor pasa por los puntos. La calcula
# `np.polyfit`, que devuelve la pendiente (cuánto sube la alegría por cada
# punto de bailabilidad) y el corte.

# %%
pend, corte = np.polyfit(limpio["danceability"],
                         limpio["valence"], 1)
r = limpio["danceability"].corr(limpio["valence"])
print("Relacion (r):", round(r, 2))
print("pendiente:", round(pend, 2), " corte:", round(corte, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Relacion (r): 0.59
# pendiente: 0.86  corte: -0.06
# ```
#
# </details>

# %% [markdown]
# La pendiente es **positiva** (0,86): sí, cuanto más bailable, más
# alegre, como intuías. Y la *fuerza* de esa relación es **0,59**
# —eso es la r, que va de 0 (ninguna) a 1 (perfecta)—: una relación real, pero
# floja. El sonido predice el ánimo *a medias*, no lo clava. Pero —y este
# «pero» es el alma del método— un número que sale de los mismos datos que lo
# inspiraron no vale de nada hasta que lo **pones a prueba**. La prueba honesta:
# esconde un trozo de canciones, ajusta la recta *sin* ellas, y que las prediga
# «a ciegas». Luego destapa el valor real y mira si acertó.

# %%
prueba = limpio.sample(frac=0.3, random_state=7)
entreno = limpio.drop(prueba.index)

p, c = np.polyfit(entreno["danceability"], entreno["valence"], 1)
pred = p * prueba["danceability"] + c
error = (pred - prueba["valence"]).abs().mean()
print("Entreno:", len(entreno), " prueba:", len(prueba))
print("Error medio de la alegria:", round(error, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Entreno: 68  prueba: 29
# Error medio de la alegria: 0.19
# ```
#
# </details>

# %% [markdown]
# Tu recta, sin haber visto esas 29 canciones, adivinó su alegría con un
# error medio de **0,19** (en una escala de 0 a 1). No es magia —0,19 no es
# poco, la relación era floja—, pero para adivinar el ánimo solo por lo bailable de
# la canción, tampoco está mal. Y este gesto —predecir sobre algo que el modelo
# **no ha visto**— es la única forma decente de saber si tu predicción sirve o
# solo repite cuanto ya sabía. Un modelo que solo acierta los datos con los que lo
# entrenaste no ha aprendido nada; solo se los ha memorizado. Toca pintarlo: la nube
# de bailabilidad contra alegría, con la recta encima.

# %%
recta_x = np.array([limpio["danceability"].min(),
                    limpio["danceability"].max()])
recta_y = pend * recta_x + corte

fig, ax = plt.subplots(figsize=(6.4, 3.2))
ax.scatter(limpio["danceability"], limpio["valence"],
           color="#0072B2", alpha=0.6)
ax.plot(recta_x, recta_y, color="#D55E00", linewidth=2,
        label="recta de tendencia")
ax.set_xlabel("bailabilidad")
ax.set_ylabel("alegria (valence)")
ax.legend()
fig.tight_layout()
fig.savefig("mis09_prediccion.pdf")

# %% [markdown]
# figure[htbp]
#  
#  mis09_prediccion
#  Cada punto, una canción, por su bailabilidad
#  (horizontal) y su alegría (vertical); la recta naranja resume la relación. Sube
#  de izquierda a derecha —más bailable, más alegre—, pero la nube es gorda: la
#  recta acierta la tendencia, no cada canción. Eso es una relación real pero
#  floja, dibujada.
#  
# figure

# %% [markdown]
# [title=Para saber más: por qué NO se predice el éxito por el
#  sonido]
# Podrías pensar: «si adivino la alegría por el sonido, ¿adivino el *éxito*?».
# Pues no, y conviene que lo compruebes tú:

# %%
mejor = catalogo["popularity"].corr(catalogo["danceability"])
print("popularity ~ danceability: r =", round(mejor, 2),
      " r2 =", round(mejor ** 2, 2))


# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# popularity ~ danceability: r = 0.25  r2 = 0.06
# ```
#
# </details>

# %% [markdown]
# El rasgo que *más* se relaciona con la popularidad (lo bailable) explica un
# **6\,%** de ella; el otro 94\,% es cosa *social* —quién la canta, en
# qué playlist entra, el momento que pilla—, no acústica. El éxito de una canción
# **no está en su sonido**. Es la trampa de siempre: que dos cosas se relacionen
# un poco no significa que una cause la otra, y aquí ni relación fuerte hay. Un
# analista honesto predice cuanto el dato sostiene (la alegría, a medias) y calla
# cuanto no (el éxito).

# %% [markdown]
# [title=Para saber más: qué hace por dentro `polyfit`]
# Una recta es \(y = a + b\,x\): \(a\) es el corte (dónde cruza) y \(b\) la pendiente
# (cuánto sube por cada paso de \(x\)). Por una nube de puntos no pasa una recta
# perfecta, así que `polyfit` busca la que se equivoca *lo menos posible*
# con todos a la vez: la que hace más pequeña la suma de las distancias (al cuadrado)
# de cada punto a la línea. Se llama *mínimos cuadrados*, y es el ladrillo con el
# que están hechos casi todos los modelos que verás de mayor. Tú le das los puntos;
# él te da la mejor recta. En el volumen adulto se deduce con álgebra; aquí te basta
# saber qué pide y qué devuelve.

# %% [markdown]
# [title=Para saber más: no estires la recta demasiado]
# Una recta de tendencia es de fiar *cerca* de los datos que la fabricaron, y
# cada vez menos según te alejas. Tus canciones van de 0,14 a 0,91 de bailabilidad;
# usar la recta para adivinar la alegría de una hipotética canción con bailabilidad
# 1,5 sería un disparate —ni existe ese valor, ni la recta sabe qué pasa tan
# lejos—. A eso se le llama **extrapolar**, y es de las trampas más comunes: la
# recta no sabe que se te acaba el dato, sigue subiendo obediente hacia el infinito.
# Tú sí lo sabes. Usa la tendencia dentro del rango de tus canciones, no fuera; y si
# predices lejos, di bien alto lo poco que puedes fiarte.

# %% [markdown]
# ### Proteger: ¿de quién es este dato?

# %% [markdown]
# Queda el séptimo paso, el que casi nadie enseña y por eso este libro insiste. Antes
# de publicar tu proyecto, la pregunta del contrato que dejamos pendiente:
# **¿de quién es este dato, y puede hacer daño a alguien?**

# %% [markdown]
# ## La victoria

# %% [markdown]
# Has recorrido el método entero sobre un dato que no era el catálogo que te daban, y
# ha hablado: tienes la firma de tu gusto, tu récord, tu comparación con margen, tu
# predicción medida y puesta a prueba, cinco figuras y una reflexión sobre a quién
# pertenece. Eso ya es un proyecto. Rematémoslo como remata un analista: con una
# **función que resume todo el hallazgo** en un parte listo para enseñar.

# %%
def informe(df):
    d = df["danceability"]
    return {
        "canciones": len(df),
        "genero_top": df["track_genre"].value_counts().idxmax(),
        "bailabilidad_media": round(d.mean(), 2),
        "mas_bailable": round(d.max(), 2),
        "menos_bailable": round(d.min(), 2),
    }

parte = informe(limpio)
for clave, valor in parte.items():
    print(clave, "->", valor)

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# canciones -> 97
# genero_top -> reggaeton
# bailabilidad_media -> 0.64
# mas_bailable -> 0.91
# menos_bailable -> 0.14
# ```
#
# </details>

# %% [markdown]
# Cinco hechos que resumen tu gusto entero, calculados —no tecleados a
# mano— por una función que servirá igual para la biblioteca de cualquiera que le
# pases. Ese diccionario *es* tu proyecto en miniatura: la respuesta a la
# pregunta con la que empezaste, en cifras que puedes defender porque sabes de dónde
# sale cada una.

# %% [markdown]
# ### ¿Lo lograste?

# %% [markdown]
# Como en cada misión, no te fías de que «parece bien»: lo compruebas. Estos tres
# guardianes vigilan las decisiones que más fácil se te habrían torcido —la
# limpieza, los valores fuera de rango y las duraciones a cero—. Si los tres callan,
# has vencido al jefe final:

# %%
assert parte["canciones"] == 97, "Revisa la limpieza."
assert parte["mas_bailable"] <= 1.0, "Bailabilidad fuera de rango."
assert (limpio["duration_ms"] > 0).all(), "Quedan duraciones a 0."
print("Lo lograste. Insignia desbloqueada: analista.")

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Lo lograste. Insignia desbloqueada: analista.
# ```
#
# </details>

# %% [markdown]
# Si ves ese mensaje, enhorabuena doble: has completado un análisis entero
# de cero a figura *y* lo has comprobado en vez de creértelo. La insignia
# **analista** es tuya. Pero ojo —y esto es lo importante—, la has ganado
# con *mi* dato. La de verdad, la que no te puede dar ningún libro, la ganas con
# el tuyo. A eso vamos en los retos.

# %% [markdown]
# ### Guarda y comparte tu trabajo

# %% [markdown]
# Un proyecto que solo vive en tu pantalla no le sirve a nadie. Antes de cerrar,
# guarda las dos cosas con valor: el **dato ya limpio** —para que otro, o tú
# mañana, no tenga que repetir la limpieza— y tus **figuras**.

# %%
limpio.to_csv("mi_musica_limpia.csv", index=False)  # el dato limpio
# las cinco figuras ya quedaron guardadas: cada bloque de dibujo
# terminaba en su propio fig.savefig(...). En Colab las descargas
# desde el panel de la carpeta, a la izquierda.
print("Guardado:", len(limpio), "canciones limpias")

# %% [markdown]
# `.to_csv(...)` escribe tu tabla en un fichero de texto, listo
# para volver a cargar con `read_csv`; el `index=False` evita que
# pandas le añada una columna de números de fila que no necesitas. Y para compartir
# el proyecto entero —código, figuras y bitácora, todo junto y ejecutable— Colab
# te lo pone fácil: el botón *Compartir* genera un enlace, y desde su menú
# puedes guardar una copia en GitHub para que cualquiera lo abra y lo reejecute. Eso
# —un cuaderno que otra persona puede abrir y correr— es un proyecto de verdad: no
# un resultado suelto, sino el camino entero, reproducible de principio a fin.

# %% [markdown]
# ### La bitácora del analista: tu primer portafolio

# %% [markdown]
# Durante toda la campaña has ido anotando tus hallazgos misión a misión en la
# bitácora. Pues bien: ese cuaderno-diario **ya es tu primer portafolio** —la
# prueba, enseñable a cualquiera, de todo cuanto sabes hacer—. Un portafolio no es
# un examen con nota; es una colección de trabajos que hablan por ti. Y para este
# proyecto final, tu entrada de bitácora debe ser la más completa de todas, porque es
# la plantilla de cualquier proyecto que hagas a partir de ahora. Anota:

# %% [markdown]
# ## Retos: elige tu nivel
#
# ★ imprescindible · ★★ te reta · ★★★ es de jefe. Y en todos: **predice antes de ejecutar**.
#
# - **★** **El género menos bailable.** Ya sabes que el reggaeton es el más bailable. Usa el `groupby` de la bailabilidad media y, con `.idxmin()`, encuentra el de media más baja. Apuesta cuál antes de mirar.
# - **★** **Pop contra rock, pero en energía.** Copia la comparación con margen, pero enfrenta pop y rock en `energy` en vez de bailabilidad. ¿Puedes concluir algo, o vuelve a ganar el margen?
# - **★** **Canciones muy alegres.** Cuenta cuántas canciones de toda tu biblioteca pasan de 0,8 de `valence`. Pista: filtra con `limpio[limpio["valence"] > 0.8]` y mira su `len`.
# - **★** **La mediana por género.** Repite la firma bailable con `.median()` en vez de `.mean()`. ¿Cambia el orden de los géneros? Si apenas cambia, ¿qué te dice eso sobre la basura que quedaba?
# - **★★** **Tu propia figura.** Dibuja la bailabilidad media por género como una *línea* con marcadores (`ax.plot(..., marker="o")`) en vez del mapa de calor. ¿Cuál cuenta mejor las diferencias?
# - **★★** **Limpiar rellenando.** En vez de tirar la canción sin energía, rellénala con la mediana de su género (`.fillna()`) antes del `dropna`. Compara la media final: ¿cuánto cambia? ¿Te fías más de una o de otra, y por qué?
# - **★★** **La media a mano.** Calcula la bailabilidad media del reggaeton sin `groupby`: filtra sus filas y usa `.mean()`. Comprueba que te da 0,77, como la tabla. Si cuadra, entiendes qué hace `groupby` por dentro.
# - **★★** **Caza un intruso nuevo.** Añade a mano una canción con `valence` de 5 (imposible: la alegría va de 0 a 1) y amplía tu limpieza para que también la cace. ¿Tu tope de «imposible» vigilaba solo la duración y el tempo? Amplíalo a los rasgos de 0 a 1.
# - **★★★** **El jefe: el método en una función.** Escribe `proyecto(df)` que reciba la tabla *sucia* y haga sola los pasos: limpiar, resumir y devolver el diccionario del informe. Pruébala con un `assert` de que devuelve 97 canciones. Acabas de empaquetar toda la campaña en un botón.
# - **★★★** **El jefe: adivina el género por el sonido.** En vez de predecir un rasgo, retoma la victoria de la misión de los modelos y entrena algo que, dados los rasgos de una canción, adivine su `track_genre`. ¿Distingue el reggaeton del classical? (Pista: son la firma más separada, tiene que acertarlos casi siempre.)
# - **★★★** **El jefe final de verdad: tu proyecto.** Este es *el* jefe, el que de verdad te hace analista. Hazlo entero, tú solo: enumerate
# - **★** **Elige una pregunta** tuya que cumpla las cuatro propiedades (concreta, medible, respondible, tuya).
# - **★** **Consigue los datos**: exporta tu biblioteca de Spotify —o filtra el catálogo a tus favoritos, o mide tú algo dos semanas—. Fírmales el contrato de las cinco preguntas.
# - **★** **Corre el método entero**: trae, interroga, limpia, ve, mide, predice, protege. No te saltes ninguno.
# - **★** **Saca al menos una figura** que conteste tu pregunta de un vistazo.
# - **★** **Escribe la bitácora** de ese proyecto como te enseñé arriba, con su honestidad: qué sabes y qué no. enumerate Cuando lo termines, no habrás hecho un ejercicio de un libro: habrás hecho **ciencia**. Ese cuaderno es tuyo, sobre algo que te importa, y no existía hasta que tú lo hiciste. Ahí, y no antes, eres analista de verdad.
#
# *Pistas y soluciones de la misión 9: en el apéndice del libro. Entra ahí **después** de intentarlo.*

# %% [markdown]
# *¿Te has atascado?* En el
# apéndice~(ver el libro: ap:sol-m09) tienes, para cada reto, primero una pista y solo
# después la solución. Pero el pacto es este: entra ahí *después* de
# haberlo intentado de verdad.

# %% [markdown]
# ## Los tropiezos del novato

# %% [markdown]
# Antes de soltarte del todo, un mapa de las trampas —las mismas en las que cae
# todo el mundo la primera vez, y que tú ya sabes esquivar porque las has sufrido en
# la campaña—. Cuando tu proyecto te dé un resultado raro, repasa esta lista: casi
# siempre el fallo es uno de estos siete.

# %% [markdown]
# ## Tu caja de herramientas

# %% [markdown]
# Esta es la chuleta del método entero: no órdenes sueltas, sino el orden de trabajo
# completo con el arma de cada paso. Pégala en la bitácora; es el guion de cualquier
# proyecto que hagas.

# %% [markdown]
# ## Cuando quieras ir en serio

# %% [markdown]
# Toda la campaña ha cabido en una pestaña del navegador, sin instalar nada, y para
# aprender ha sido perfecto. Pero llega un momento —cuando un proyecto te importa
# de verdad, cuando quieres que corra idéntico dentro de un año o que otra persona lo
# reejecute sin sustos— en que apetece dar el salto al taller de los mayores. No lo
# necesitas para nada de cuanto has hecho; está ahí para cuando lo quieras.

# %% [markdown]
# [title=Para saber más: git en tres órdenes]
# No te asustes: el git de andar por casa cabe en tres gestos. `git add` pone
# tus cambios «en la cola»; `git commit -m "lo que hice"` los guarda para
# siempre con una nota tuya; `git push` los sube a la nube (por ejemplo, a
# GitHub). A partir de ahí tienes una máquina del tiempo: cada *commit* es una
# foto de tu proyecto a la que siempre puedes volver, y su nota recuerda qué
# cambiaste y por qué. Suena a mucho para una biblioteca de música, pero el día que un
# proyecto tuyo crezca —o que lo hagáis entre varios— git es lo que te ahorra el
# caos de acabar con diez ficheros llamados «definitivo», «definitivo_bueno» y
# «definitivo_de_verdad».

# %% [markdown]
# El puente hacia ese mundo es el volumen adulto del que nace este libro:
# *Python para la Ciencia de Datos*. Allí está el álgebra que aquí dejamos en
# cajas, la ingeniería que aquí escondimos, y la misma música tratada con todo el
# rigor. Si te ha picado el gusanillo —y espero que sí—, ese es tu siguiente paso.
# Y para el gran salto de estilo, dos clásicos: la filosofía de Python en veinte
# líneas (escribe `import this` y léela; sigue siendo verdad
# ) y, cuando quieras escribir código del que presumir,
# .

# %% [markdown]
# [title=Para saber más: el cuaderno también se comprueba entero]
# Antes de enseñar un proyecto, hazle la prueba de fuego de la reproducibilidad: en
# Colab, *Entorno de ejecución* *Reiniciar y ejecutar
# todo*. Borra toda la memoria y lo corre limpio, de la primera celda a la última. Si
# sale lo mismo, tu proyecto es sólido; si algo se rompe, mejor descubrirlo tú ahora
# que otro después. En un estudio de más de un millón de cuadernos públicos, la
# mayoría no volvía a dar el mismo resultado, casi siempre por celdas ejecutadas en
# desorden . Que tu portafolio no sea de esos: un
# resultado que no se puede repetir no es un resultado, es una anécdota.
