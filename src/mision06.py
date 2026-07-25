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
# # Misión 6 — Mide sin engañarte
#
# Cuaderno de la misión 6 de *Ciencia de Datos para futuros científicos*.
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
# «El reggaeton es lo más bailable que hay.» Lo has oído mil veces: en el patio, en
# las fiestas, en cualquier discusión sobre música. Suena a verdad. Pero un analista
# no repite lo que suena a verdad —lo **mide**—. Y ahí empieza el problema
# de esta misión, que es más resbaladizo de lo que parece: en cuanto pones dos
# números uno al lado del otro, casi nunca son iguales. Cómo de bailable es el
# reggaeton saldrá distinto del pop; el pop, distinto del rock; el rock, distinto
# del funk. *Siempre* hay una diferencia. La pregunta de verdad no es «¿son
# distintos?» —lo son casi por definición—, sino otra mucho más incómoda:
# **¿esa diferencia significa algo, o es puro azar?**

# %% [markdown]
# ## La herramienta

# %% [markdown]
# ### Un número para resumir una sesión entera

# %% [markdown]
# Ya fabricaste la **media** en la Misión 1: sumar todo y dividir entre
# cuántos hay. Entonces era un ejercicio; ahora es una herramienta con un trabajo
# serio —aplastar muchos números en uno solo que los represente—. Una sesión de
# un DJ son decenas de canciones; una lista de reproducción, cientos. Nadie las
# juzga una a una. La media las resume en una cifra: «¿cómo de bailable fue, en
# conjunto, esta sesión?».

# %%
sesion = [0.72, 0.75, 0.71, 0.78, 0.74, 0.20]
media = sum(sesion) / len(sesion)
print("Suma:", round(sum(sesion), 2), " Canciones:", len(sesion))
print("Danceability media:", round(media, 2))


# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Suma: 3.9  Canciones: 6
# Danceability media: 0.65
# ```
#
# </details>

# %% [markdown]
# Seis canciones de una sesión, resumidas en un `0.65`. Cómodo\
# pero mira esas seis con lupa antes de seguir: 0,72, 0,75, 0,71, 0,78, 0,74 y
# *cero coma veinte*. Cinco de ellas rondan el 0,7 (temazos que llenan la
# pista); la sexta se hunde en 0,20 (pongamos que una balada lentísima se coló entre
# tema y tema). Y la media dice 0,65, un número por el que **no pasó casi
# ninguna canción de la sesión**: casi todas estuvieron bastante por encima, y una,
# muy por debajo. La media es honrada, pero tiene una debilidad —y aprender a
# verla es tu primer paso hacia no engañarte—.

# %% [markdown]
# ### La media se deja engañar: la mediana

# %% [markdown]
# La media suma *todo*, así que un solo valor perdido tira de ella como un imán.
# Esa balada de 0,20 no es «una sesión un poco menos bailable»: es un valle raro, y
# sin embargo empuja el resumen de la sesión entera hacia abajo. Para no dejarte
# engañar por un valor perdido existe otra forma de encontrar el centro, más terca y
# más lista: la **mediana**. Su receta no suma nada; **ordena** los valores
# de menor a mayor y se queda con el del medio —el que parte la lista en dos
# mitades iguales—.

# %%
def mediana(valores):
    orden = sorted(valores)
    n = len(orden)
    centro = n // 2
    if n % 2 == 1:                    # impar: hay uno justo en medio
        return orden[centro]
    return (orden[centro - 1] + orden[centro]) / 2  # par: promedio de los dos

sesion = [0.72, 0.75, 0.71, 0.78, 0.74, 0.20]
print("Ordenados:", sorted(sesion))
print("Media:  ", round(sum(sesion) / len(sesion), 2))
print("Mediana:", mediana(sesion))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Ordenados: [0.2, 0.71, 0.72, 0.74, 0.75, 0.78]
# Media:   0.65
# Mediana: 0.73
# ```
#
# </details>

# %% [markdown]
# Ahí está la diferencia, y es enorme: la media dice 0,65 y la mediana
# dice 0,73. ¿Cuál miente? Ninguna —cuentan cosas distintas—. La mediana es el
# valor de en medio: la mitad de las canciones quedaron por debajo de 0,73 y la
# mitad por encima. Esa balada de 0,20, para la mediana, es *un valor más* de la
# mitad de abajo: da igual que valga 0,20 o que valga 0,05, sigue siendo «una de las
# bajas», y el del medio no se mueve. Por eso la mediana **resiste los
# valles y los picos**. La media, en cambio, se los traga enteros. Cuando hay seis
# valores y la lista es par, la mediana promedia los dos del centro (0,72 y 0,74
#  0,73); con lista impar, es directamente el del medio.

# %% [markdown]
# [title=Para saber más: la mediana con la lista al revés]
# Fíjate en el truco de `n // 2`. Con una lista de 6 elementos (posiciones 0
# a 5), `6 // 2` da 3, y los dos del centro son el `[2]` y el
# `[3]` —por eso el código promedia `orden[centro - 1]` y
# `orden[centro]`—. Con una lista impar de 7 (posiciones 0 a 6),
# `7 // 2` da 3, y el del medio es justo el `[3]`: tres por debajo,
# tres por encima. La división entera `//` que aprendiste en la Misión 1 no
# era un capricho: aquí encuentra el centro exacto sin equivocarse ni con listas
# pares ni impares.

# %% [markdown]
# Como la media, la mediana ya viene hecha en las herramientas de un analista. La
# biblioteca `numpy` —la caja de cálculo con la que trabaja todo el mundo
# que hace ciencia de datos— trae las dos, y coinciden con las tuyas al dígito:

# %%
import numpy as np

sesion = [0.72, 0.75, 0.71, 0.78, 0.74, 0.20]
print("Media (numpy):  ", round(np.mean(sesion), 2))
print("Mediana (numpy):", np.median(sesion))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Media (numpy):   0.65
# Mediana (numpy): 0.73
# ```
#
# </details>

# %% [markdown]
# Igual que en la Misión 1 fabricaste la media a mano *antes* de
# usar el atajo, ahora ya sabes lo que `np.median` hace por dentro: ordenar y
# partir por la mitad. No es una caja negra; es tu propia receta, más rápida. A
# partir de aquí puedes tirar de `np.mean` y `np.median` con toda la
# confianza del mundo.

# %% [markdown]
# ### ¿Media o mediana? Cuándo fiarte de cada una

# %% [markdown]
# No es que una sea buena y otra mala: cuentan historias distintas, y el analista
# elige según la pregunta. Una regla que casi nunca falla:

# %%
reggaeton = musica[musica["track_genre"] == "reggaeton"]["danceability"]
print("reggaeton -> media:", round(reggaeton.mean(), 3),
      " mediana:", round(reggaeton.median(), 3))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# reggaeton -> media: 0.772  mediana: 0.795
# ```
#
# </details>

# %% [markdown]
# La media (0,772) queda por *debajo* de la mediana (0,795). No es
# casualidad: son unas pocas canciones de reggaeton flojas de baile —esas más de
# escuchar que de bailar— tirando de la media hacia abajo, mientras la mediana
# —el valor de la canción típica— se queda tranquila arriba. Casi cualquier
# grupo de datos del mundo real tiene alguna cola así. Por eso saber leer las dos
# cifras te salva de titulares tramposos. (Este código usa el `musica` que
# cargaremos en un momento; guárdalo en la cabeza y volvemos a él.)

# %% [markdown]
# ### El centro no basta: la dispersión

# %% [markdown]
# Aquí va la trampa más peligrosa de todas, y cae en ella gente muy lista: creer
# que con el centro ya está todo dicho. No lo está, ni de lejos. Mira estas dos
# listas de reproducción, cada una con cinco canciones:

# %%
import numpy as np

lista_a = [0.68, 0.71, 0.69, 0.72, 0.70]
lista_b = [0.50, 0.90, 0.60, 0.80, 0.70]
print("Media A:", np.mean(lista_a), " Media B:", np.mean(lista_b))
print("Rango A:", round(max(lista_a) - min(lista_a), 2),
      " Rango B:", round(max(lista_b) - min(lista_b), 2))
print("Desviacion A:", round(np.std(lista_a), 2))
print("Desviacion B:", round(np.std(lista_b), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Media A: 0.7  Media B: 0.7
# Rango A: 0.04  Rango B: 0.4
# Desviacion A: 0.01
# Desviacion B: 0.14
# ```
#
# </details>

# %% [markdown]
# **La misma media exacta**: las dos listas marcan 0,70. Si te
# quedaras ahí, dirías «bailan igual» —y estarías engañándote a lo grande—. La
# lista A es un remanso: todas sus canciones pegaditas entre 0,68 y 0,72, un baile
# constante. La lista B es una montaña rusa: canciones de 0,50 y canciones de 0,90,
# de estar sentado a saltar. Suenan completamente distintas, y la media, ella sola,
# te lo ocultaba. Para no caer, todo número que resume necesita un compañero que
# diga **cuánto se dispersan** los datos a su alrededor. Dos formas de medirlo:

# %%
lista_b = [0.50, 0.90, 0.60, 0.80, 0.70]
media = sum(lista_b) / len(lista_b)
cuadrados = [round((x - media) ** 2, 4) for x in lista_b]
varianza = sum(cuadrados) / len(lista_b)
print("Distancias al cuadrado:", cuadrados)
print("Desviacion tipica:", round(varianza ** 0.5, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Distancias al cuadrado: [0.04, 0.04, 0.01, 0.01, 0.0]
# Desviacion tipica: 0.14
# ```
#
# </details>

# %% [markdown]
# La receta, paso a paso: a cada canción le restas la media (así sabes lo
# lejos que cae), lo elevas al cuadrado (para que las distancias por abajo no se
# cancelen con las de por arriba, y de paso castigar más a las muy lejanas), lo
# promedias todo —eso se llama *varianza*— y, al final, le haces la raíz
# cuadrada para volver a las unidades de siempre. Sale 0,14, clavado a lo que dio
# `np.std`. Reconoce el patrón: es el mismo bucle de sumar-y-dividir de la
# media, con un par de pasos más. No hay magia; hay una cuenta que ahora entiendes.

# %% [markdown]
# [title=Para saber más: la fórmula de la desviación típica]
# En el idioma de los matemáticos, todo ese párrafo cabe en un renglón. Si los
# datos son x_1, x_2, , x_n y su media es x, la desviación típica
# s es
# \[
#  s \;=\; 1n_i=1^n (x_i - x)^2 .
# \]
# Léela de dentro afuera y reconocerás tu código: (x_i - x) es «lo lejos
# que cae cada canción», el cuadrado son tus `cuadrados`, el dividido
# entre n es tu `varianza`, y la raíz es tu `** 0.5`. La fórmula y
# el bucle son la misma idea en dos idiomas. (Un detalle de letra pequeña: cuando
# los datos son una *muestra* de algo más grande, se divide entre n-1 en vez
# de entre n, y las herramientas no se ponen de acuerdo: `np.std` divide
# entre n, como tu receta, y el `.std()` de `pandas` entre n-1.
# A `numpy` se le pide el otro con `np.std(x, ddof=1)` —lo verás
# más adelante—. Con unas decenas de datos la diferencia es minúscula, así que
# por ahora no te preocupe; pero cuando dos herramientas te den desviaciones que no
# cuadran del todo, ya sabes por dónde mirar.)

# %% [markdown]
# Grábate esta pareja, porque es media misión: **un centro nunca viaja
# solo**. La media sin la dispersión es como decir «esta lista tiene una danceability
# media de 0,7» sin avisar de si es un baile constante o un vaivén de baladas y
# temazos. Centro *y* dispersión, siempre juntos.

# %% [markdown]
# ### Partir en cuatro: los cuartiles

# %% [markdown]
# La mediana partía los datos en dos mitades. Si sigues cortando por ahí sale una
# forma más rica de describir la dispersión sin depender de la media para nada: los
# **cuartiles**, que parten los datos ordenados en cuatro montones iguales. El
# primer cuartil (lo llaman Q1) deja por debajo la cuarta parte más baja; el segundo
# es la propia mediana; el tercero (Q3), las tres cuartas partes. La orden
# `np.percentile` los saca de un tiro —un percentil es «el valor por debajo
# del cual queda tal porcentaje de los datos», así que Q1 es el percentil 25, la
# mediana el 50 y Q3 el 75—:

# %%
import numpy as np

q1, q2, q3 = np.percentile(reggaeton, [25, 50, 75])
print("Q1 (25%):", round(q1, 2))
print("Mediana (50%):", round(q2, 2))
print("Q3 (75%):", round(q3, 2))
print("Rango intercuartil:", round(q3 - q1, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Q1 (25%): 0.71
# Mediana (50%): 0.8
# Q3 (75%): 0.83
# Rango intercuartil: 0.13
# ```
#
# </details>

# %% [markdown]
# Lee la ficha del reggaeton de un vistazo: la cuarta parte de las
# canciones menos bailables quedó por debajo de 0,71 (Q1); la mitad, por debajo de
# 0,80 (la mediana); y solo la cuarta parte más movida pasó de 0,83 (Q3). La
# distancia entre Q1 y Q3 —el **rango intercuartil**, aquí 0,13— es otra
# medida de dispersión, y de las buenas: dice «cómo de ancha es la mitad central de
# las canciones» e ignora por completo los valores raros de los dos extremos, igual
# de terca que la mediana. Cuando quieras describir un grupo sin que un valor loco te
# descuadre el retrato, tira de cuartiles.

# %% [markdown]
# [title=Para saber más: la caja que resume un grupo]
# Con cinco números —mínimo, Q1, mediana, Q3 y máximo— se dibuja el famoso
# *diagrama de caja* (o *box plot*): una caja que va de Q1 a Q3 con la
# mediana marcada dentro y dos «bigotes» hacia los extremos. De un vistazo enseña el
# centro, la dispersión y si hay valores fuera de lo normal, sin necesidad de la
# media ni de la desviación típica. Lo verás por todas partes en cuanto mires datos
# de verdad; ahora ya sabes qué significan sus cinco líneas.

# %% [markdown]
# ### Ahora sí, la música de verdad

# %% [markdown]
# Basta de listas de juguete. Trae el catálogo real —el mismo `musica.csv`
# que descargaste y limpiaste en las misiones anteriores, ya servido en tu
# cuaderno— y hazle la primera pregunta seria. Cada fila es una canción con su
# `danceability` ya medida, del 0 al 1; no hay que promediar nada para tener
# un número por canción, ya viene puesto de fábrica.

# %%
import pandas as pd

musica = pd.read_csv("musica.csv")
print("Canciones en el catalogo:", len(musica))
print("Generos distintos:", musica["track_genre"].nunique())

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Canciones en el catalogo: 3351
# Generos distintos: 114
# ```
#
# </details>

# %% [markdown]
# Tres mil trescientas cincuenta y una canciones, repartidas en 114
# géneros. Antes de enfrentar el reggaeton contra el resto, un analista honesto mira
# el panorama entero: ¿qué géneros son, de verdad, los más bailables? Ese
# `groupby` que aprendiste con `pandas` en la Misión 3 hace aquí un
# trabajo precioso: agrupa todas las canciones de cada género y les saca la media de
# danceability, dejándote un solo número por género. Ordénalos de mayor a menor y
# asómate a la cima:

# %%
ranking = (musica.groupby("track_genre")["danceability"]
           .mean().sort_values(ascending=False).round(3))
print(ranking.head(5))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# track_genre
# chicago-house    0.792
# kids             0.781
# latin            0.776
# dancehall        0.774
# reggaeton        0.772
# Name: danceability, dtype: float64
# ```
#
# </details>

# %% [markdown]
# Sorpresa, y de las que a un juez le encantan: el reggaeton, con 0,772 de
# media, es muy bailable\ pero **no el más bailable**. Va el quinto. Por
# delante tiene el chicago-house, la música infantil (`kids`), el latin y el
# dancehall. O sea: si tu pregunta fuera «¿es el reggaeton *el* más bailable de
# todos?», la respuesta honrada sería **no**. Pero el encargo pregunta otra
# cosa —«¿es más bailable que *el resto*?»—, y esas dos preguntas no son la
# misma. Guárdate esta distinción, que es de juez: se responde a la pregunta que te
# hacen, ni una más ni una menos. Para el encargo, parte el catálogo en dos: el
# reggaeton por un lado, y *todo lo demás* —los otros 113 géneros— por el
# otro, ese «resto» contra el que compites.

# %%
reggaeton = musica[musica["track_genre"] == "reggaeton"]["danceability"]
resto = musica[musica["track_genre"] != "reggaeton"]["danceability"]

for nombre, grupo in [("Reggaeton", reggaeton), ("Resto", resto)]:
    print(nombre,
          "-> canciones:", len(grupo),
          " media:", round(grupo.mean(), 2),
          " mediana:", round(grupo.median(), 2),
          " desviacion:", round(grupo.std(), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Reggaeton -> canciones: 30  media: 0.77  mediana: 0.8  desviacion: 0.08
# Resto -> canciones: 3321  media: 0.58  mediana: 0.59  desviacion: 0.17
# ```
#
# </details>

# %% [markdown]
# Léelo despacio, que hay mucho. El reggaeton tiene 30 canciones, con una
# media de 0,77 y una mediana de 0,80 muy cerca —señal de que las canciones de
# reggaeton son bastante parejas entre sí, sin locuras—. El resto son 3321
# canciones, con media 0,58: mucho menos bailables, en conjunto. Y fíjate en la
# dispersión: la del resto (0,17) es más del doble que la del reggaeton (0,08).
# Lógico: el «resto» mezcla clásica, metal, jazz, ambient\ de todo; el
# reggaeton es un género apretado, casi siempre en la zona alta del baile.

# %%
resumen = pd.DataFrame({"reggaeton": reggaeton.describe(),
                        "resto": resto.describe()}).round(2)
print(resumen)

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
#        reggaeton    resto
# count      30.00  3321.00
# mean        0.77     0.58
# std         0.08     0.17
# min         0.63     0.00
# 25%         0.71     0.47
# 50%         0.80     0.59
# 75%         0.83     0.70
# max         0.91     0.98
# ```
#
# </details>

# %% [markdown]
# En ocho renglones tienes la ficha completa de los dos grupos: cuántas
# canciones (`count`), la media (`mean`), la desviación típica
# (`std`), el mínimo y el máximo, y los tres cuartiles (`25%`,
# `50%` —la mediana— y `75%`). Mira el dato que más grita: la
# canción *menos* bailable de todo el reggaeton marca 0,63 (`min`), y
# sin embargo el resto baja hasta 0,00 (`min`) —algún tema ambient o de
# estudio, imposible de bailar—. O sea: el reggaeton más soso sigue siendo más
# bailable que un montón de canciones del resto. Ya intuyes la respuesta —el
# reggaeton pide más pista—, pero un juez no sentencia con una intuición. Falta
# ponerle número a la duda. Antes, mírales la cara a esos dos grupos.

# %% [markdown]
# ### Una diferencia puede ser pura suerte

# %% [markdown]
# Este es el corazón de la misión, así que léelo dos veces. Vamos a demostrar algo
# que suena imposible: que puedes coger **un solo montón de canciones, sin
# ninguna diferencia real por dentro**, partirlo en dos al azar\ y que las dos
# mitades tengan danceability media distinta. Diferencias que salen *de la
# nada*, solo porque el azar reparte desigual. Si entiendes esto, no vuelves a
# tragarte una diferencia pequeña en tu vida.

# %%
import numpy as np

rng = np.random.default_rng(2026)
pot = rng.normal(0.58, 0.17, 60).round(2)  # 60 canciones del MISMO monton
rng.shuffle(pot)                           # barajar
g1 = pot[:30].mean()                       # primeras 30
g2 = pot[30:].mean()                       # ultimas 30
print("Grupo 1:", round(g1, 2), " Grupo 2:", round(g2, 2))
print("Diferencia inventada:", round(g1 - g2, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Grupo 1: 0.59  Grupo 2: 0.65
# Diferencia inventada: -0.06
# ```
#
# </details>

# %% [markdown]
# ¡Una diferencia de 0,06 salida de la nada! Los dos grupos son el mismo
# tipo de canción —no hay ningún «grupo más bailable»—, y aun así uno marca 0,59
# y el otro 0,65. No es un error: es el azar repartiendo. Si te hubieran dado solo
# esos dos grupos, sin saber su origen, habrías podido jurar que el segundo es «más
# bailable». Y habrías hecho el ridículo. Ahora bien, ¿este 0,06 fue mala suerte de
# una vez, o el azar siempre inventa diferencias así de gordas? Para saberlo, no lo
# hagas una vez: hazlo diez mil, y mira qué tamaño tienen esas diferencias
# inventadas.

# %%
rng = np.random.default_rng(2026)
pot = rng.normal(0.58, 0.17, 60).round(2)

difs = []
for _ in range(10000):
    rng.shuffle(pot)
    difs.append(pot[:30].mean() - pot[30:].mean())

difs = np.array(difs)
print("Repartos probados:", len(difs))
print("Diferencia tipica por puro azar:", round(difs.std(), 2))
print("La mayor diferencia por azar:   ", round(np.abs(difs).max(), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Repartos probados: 10000
# Diferencia tipica por puro azar: 0.04
# La mayor diferencia por azar:    0.17
# ```
#
# </details>

# %% [markdown]
# Aquí está la lección que convierte a un crédulo en un juez. Repartiendo
# al azar diez mil veces *el mismo montón sin diferencias*, las medias de las
# dos mitades se separaron típicamente unas 0,04 unidades, y en algún reparto con
# muy mala suerte llegaron a separarse **0,17**. O sea: por puro azar, sin nada
# real detrás, aparecen diferencias de hasta 0,17. Piensa en lo que eso significa.
# Si mañana comparas dos géneros y te sale una diferencia de 0,04, o de 0,08, o
# incluso de 0,15, **no puedes gritar victoria**: el azar solito produce
# diferencias de ese tamaño a todas horas. Solo cuando la diferencia es tan grande
# que el azar *jamás* la produciría —como los 0,19 del reggaeton contra el
# resto, más grandes que la mayor que fabricó el azar en diez mil intentos— puedes
# sentenciar sin miedo. La pregunta clave de todo analista honesto queda por fin
# formulada: *¿es mi diferencia más grande que las que inventa la casualidad?*

# %% [markdown]
# ### El margen: no me fío del último dígito

# %% [markdown]
# Ese temblor del azar tiene una consecuencia preciosa, y es la idea más importante
# que te llevas de esta misión: **ningún número medido es exacto**. Cuando
# dices «la media del reggaeton es 0,77», no quieres decir que sea *clavado*
# 0,77. Si hubieras cogido otras 30 canciones de reggaeton distintas te habría
# salido 0,76, o 0,78, algo cercano pero no idéntico. El último dígito baila. Un
# analista honesto no esconde ese baile: lo declara. A ese «más o menos» se le llama
# **margen**, y la forma de decirlo es: «la media es 0,77, y no me fío del
# último dígito; el de verdad anda a menos de 0,04 de aquí».

# %%
import numpy as np

def margen(grupo):
    error = grupo.std() / np.sqrt(len(grupo))
    return 1.96 * error

print("Reggaeton:", round(reggaeton.mean(), 2),
      "+-", round(margen(reggaeton), 2))
print("Resto:   ", round(resto.mean(), 2),
      "+-", round(margen(resto), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Reggaeton: 0.77 +- 0.03
# Resto:    0.58 +- 0.01
# ```
#
# </details>

# %% [markdown]
# Ya tienes tus dos números *con su duda puesta*. La media del
# reggaeton es 0,77, más o menos 0,03: el valor de verdad está, casi con seguridad,
# entre 0,74 y 0,80. La del resto, 0,58 más o menos 0,01: entre 0,57 y 0,59. Fíjate
# en lo distinto que es cada margen —el del reggaeton es unas cinco veces el del
# resto— porque el resto son 3321 canciones y el reggaeton solo 30: muchos
# más datos afinan mucho más. Ese «0,77 0,03» se llama, en cristiano de
# analista, un **intervalo de confianza**, y es la manera honrada de dar
# cualquier resultado medido. Nunca un número pelado: siempre un número con su
# margen.

# %% [markdown]
# [title=Para saber más: la fórmula del intervalo de confianza]
# El intervalo de confianza del 95\,% para una media es
# \[
#  x \;\; 1,96 sn,
# \]
# donde x es la media, s la desviación típica y n el número de datos.
# La parte de después del es tu función `margen`. Descífrala con lo que
# ya sabes: en el numerador va la dispersión s (más desparrame, más margen); en el
# denominador, n (más datos, menos margen —pero ojo, la raíz cuadrada:
# para afinar el margen a la mitad no basta el doble de datos, hacen falta
# *cuatro* veces más—). ¿Y el 1,96? Es el número que hace que el intervalo
# atrape el valor verdadero el 95\,% de las veces; sale de la famosa campana de
# Gauss, la forma que toman las medias cuando juntas muchos datos. Si te conformas
# con acertar el 90\,% de las veces, el factor baja a 1,64; si quieres el 99\,%,
# sube a 2,58. Más confianza, intervalo más ancho: no hay almuerzo gratis.

# %% [markdown]
# [title=Para saber más: lo que el margen NO significa]
# Cuidado con una confusión que cae hasta gente experta. Cuando dices «la media es
# 0,77 0,03 con un 95\,% de confianza», eso **no** significa que haya
# un 95\,% de probabilidad de que el valor verdadero esté entre 0,74 y 0,80 —el
# valor verdadero es un número fijo, está ahí o no está—. Significa algo más sutil
# y más honesto: si repitieras la medición muchísimas veces, cada vez con canciones
# nuevas, el 95\,% de los intervalos que calcularías atraparían el valor verdadero.
# Es una promesa sobre el *método*, no sobre este intervalo concreto. En la
# práctica se usa como «el valor de verdad anda por aquí, casi seguro», y para un
# analista honesto eso basta; pero conviene saber que la frase exacta es esa. Si
# alguna vez oyes «hay un 95\,% de probabilidad de que la media esté en este rango»,
# sabrás que quien lo dice ha simplificado de más.

# %% [markdown]
# [title=Para saber más: el margen sin fórmula, el bootstrap]
# Hay una forma de sacar el margen que no usa ninguna fórmula, solo fuerza bruta y
# una idea genial llamada *bootstrap* (de «tirar de los cordones de las propias
# botas»). La idea: si tus 30 canciones de reggaeton son una muestra del reggaeton
# del mundo, finge que son *el reggaeton entero* y saca de ellas, al azar y con
# repetición, otras 30 canciones; calcula su media; repítelo diez mil veces. Esas
# diez mil medias dibujan, ellas solas, cuánto podría bailar tu media —y su margen
# sale de mirar dónde caen el 95\,% centrales—.

# %%
rng = np.random.default_rng(2026)
valores = reggaeton.values
medias = []
for _ in range(10000):
    muestra = rng.choice(valores, size=len(valores), replace=True)
    medias.append(muestra.mean())

medias = np.array(medias)
bajo, alto = np.percentile(medias, [2.5, 97.5])
print("Media:", round(medias.mean(), 2))
print("Margen por bootstrap: entre", round(bajo, 2), "y", round(alto, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Media: 0.77
# Margen por bootstrap: entre 0.74 y 0.8
# ```
#
# </details>

# %% [markdown]
# El bootstrap dice: entre 0,74 y 0,80. Y la fórmula decía 0,77 0,03, o sea
# entre 0,74 y 0,80. **Prácticamente lo mismo**, por dos caminos que no se
# parecen en nada. Cuando dos métodos honestos coinciden, puedes fiarte del
# resultado —y de paso entiendes que el margen no es un truco de la fórmula, sino
# algo real del dato—.

# %% [markdown]
# ### ¿Cuántos datos hacen falta?

# %% [markdown]
# De las dos cosas que mueven el margen —la dispersión y la cantidad de datos—,
# la segunda está en tus manos: siempre puedes reunir más canciones. Pero, ¿cuánto
# ayuda cada canción nueva? Aquí hay una sorpresa que conviene conocer *antes*
# de ponerte a recoger datos como un poseso. Deja fija la dispersión (pongamos la del
# reggaeton, 0,08) y mira cómo encoge el margen según cuántas canciones midas:

# %%
import numpy as np

for n in [5, 10, 30, 100, 300]:
    margen = 1.96 * 0.08 / np.sqrt(n)
    print("Con", n, "canciones -> margen +-", round(margen, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Con 5 canciones -> margen +- 0.07
# Con 10 canciones -> margen +- 0.05
# Con 30 canciones -> margen +- 0.03
# Con 100 canciones -> margen +- 0.02
# Con 300 canciones -> margen +- 0.01
# ```
#
# </details>

# %% [markdown]
# La primera lección es la que esperabas: más datos, menos margen. Con 5
# canciones tu media tiembla en 0,07; con 30, en 0,03; con 300, en
#  0,01. Pero mira los saltos con lupa y verás la trampa escondida: pasar de 5
# a 30 canciones (seis veces más trabajo) baja el margen de 0,07 a 0,03, un recorte
# enorme; en cambio, pasar de 30 a 300 (diez veces más trabajo) solo lo baja de 0,03
# a 0,01. **Cada dato nuevo afina menos que el anterior.** Es la raíz cuadrada
# de la fórmula del margen haciendo de las suyas: para partir el margen por la mitad
# no basta con el doble de datos, hacen falta *cuatro* veces más. Por eso un
# analista listo no persigue la certeza absoluta —costaría infinito—: recoge
# datos hasta que el margen sea lo bastante pequeño para contestar *su*
# pregunta, y ahí para. Con 30 canciones de reggaeton y un margen de 0,03, la
# pregunta del encargo estaba más que servida.

# %% [markdown]
# ### Redondear con honradez

# %% [markdown]
# El margen tiene una consecuencia práctica que casi nadie respeta y que a ti te va
# a distinguir: te dice **cuántas cifras tienes derecho a enseñar**. Cuando el
# ordenador calcula la diferencia reggaeton-resto, escupe algo como
# `0.19197`. Da la tentación de copiarlo tal cual —parece más
# científico—. Pero es justo lo contrario: es **mentir con precisión falsa**.
# Si tu margen es 0,03, el tercer decimal (el 1 de 0,191) ya está bailando, y el
# resto es puro ruido. Enseñarlos es fingir una exactitud que no tienes.

# %%
diferencia = 0.19197
margen = 0.03
print("Cifra cruda:", diferencia)
print("Cifra honrada:", round(diferencia, 2), "+-", margen)

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Cifra cruda: 0.19197
# Cifra honrada: 0.19 +- 0.03
# ```
#
# </details>

# %% [markdown]
# La regla del analista honrado: **redondea el resultado hasta donde
# el margen deja de temblar**. Con un margen de 0,03, la respuesta es «0,19», dos
# decimales —más allá, inventas—. Un titular que presume de «un 19,197\,% más
# bailable» está, sin saberlo, gritando que quien lo escribió no entiende sus
# propios datos. Ya lo hiciste sin darte cuenta con `round(dif, 2)` en cada
# listado de esta misión; ahora sabes que ese `round` no era por comodidad:
# era por honradez. Precisión de más es una forma de engaño tan fea como la falta de
# margen.

# %% [markdown]
# ### Comparar dos grupos con honestidad

# %% [markdown]
# Ya tienes todas las piezas. Comparar dos grupos con honestidad es, resumido, esto:
# no mires solo si sus medias difieren —difieren casi siempre—, mira si sus
# **márgenes se pisan**. Si los dos intervalos se solapan, los grupos podrían
# ser el mismo y el azar; si están claramente separados, la diferencia es de fiar.
# La forma más limpia de decidirlo es mirar la **diferencia de las dos medias
# con su propio margen** y preguntar una sola cosa: *¿el cero cae dentro de ese
# margen?*

# %%
dif = reggaeton.mean() - resto.mean()
error_dif = np.sqrt(reggaeton.std()**2 / len(reggaeton)
                    + resto.std()**2 / len(resto))
margen_dif = 1.96 * error_dif
print("Diferencia:", round(dif, 2), "+-", round(margen_dif, 2))
print("Entre", round(dif - margen_dif, 2),
      "y", round(dif + margen_dif, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Diferencia: 0.19 +- 0.03
# Entre 0.16 y 0.22
# ```
#
# </details>

# %% [markdown]
# La diferencia entre reggaeton y resto es de 0,19, y su margen es 0,03:
# está, casi con seguridad, entre 0,16 y 0,22. ¿Cae el cero ahí dentro? Ni de
# lejos —el intervalo entero está muy por encima de cero—. Traducción: es
# **imposible** que esta diferencia sea casualidad. El reggaeton es más
# bailable que el resto, y punto. Compáralo con lo que aprendiste antes: el azar
# inventaba diferencias de hasta 0,17; esta es de 0,19, con margen de 0,03. No hay
# partido.

# %%
reggae = musica[musica["track_genre"] == "reggae"]["danceability"]
dif = reggaeton.mean() - reggae.mean()
error = np.sqrt(reggaeton.std()**2 / len(reggaeton)
                + reggae.std()**2 / len(reggae))
print("Reggaeton:", round(reggaeton.mean(), 2),
      " Reggae:", round(reggae.mean(), 2))
print("Diferencia:", round(dif, 2), "+-", round(1.96 * error, 2))
print("Entre", round(dif - 1.96*error, 2),
      "y", round(dif + 1.96*error, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Reggaeton: 0.77  Reggae: 0.76
# Diferencia: 0.01 +- 0.04
# Entre -0.03 y 0.05
# ```
#
# </details>

# %% [markdown]
# Aquí está la otra cara, y es la que separa a un juez de un fanfarrón.
# Reggaeton marca 0,77 y reggae 0,76: *son distintos*, el reggaeton parece un
# pelín más bailable. Un crédulo titularía «¡el reggaeton supera al reggae del que
# nació!». Pero mira el margen: la diferencia es 0,01 con un margen de 0,04, o
# sea, en algún punto entre -0,03 y 0,05. Y **el cero cae de lleno
# dentro de ese intervalo**. Eso significa que la diferencia de 0,01 cabe entera
# dentro del temblor del azar: es perfectamente posible que reggaeton y reggae
# bailen igual y que ese 0,01 sea puro reparto de la suerte, como los que fabricabas
# antes. La respuesta honrada no es «el reggaeton gana» ni «el reggae gana». Es la
# respuesta más valiente de un analista: **«no se puede decidir»**. Fíjate en la
# figura~(ver el libro: fig:m06-margen): el reggaeton contra el resto vive en otro planeta,
# pero reggaeton y reggae se pisan los márgenes por completo.

# %% [markdown]
# [title=Para saber más: ¿mirar los dos intervalos o su diferencia?]
# Hay dos maneras de decidir si dos grupos difieren, y no son idénticas. La rápida:
# dibujar el intervalo de cada grupo y ver si se solapan —reggaeton [0,74;
# 0,80] y resto [0,57; 0,59] no se tocan; reggaeton [0,74; 0,80] y
# reggae [0,73; 0,79] se montan casi enteros—. La rigurosa: la que usamos en
# el código, mirar el intervalo de la *diferencia* y ver si contiene el cero.
# Casi siempre dan la misma respuesta, pero cuando el caso está muy justo pueden
# discrepar: dos intervalos pueden solaparse un poquito y, aun así, el de la
# diferencia excluir el cero. ¿Por qué? Porque al restar las dos medias las
# incertidumbres no se suman a lo bruto, se combinan con una raíz cuadrada, y el
# margen de la diferencia sale algo más estrecho de lo que el ojo sospecha. Regla
# práctica: para decidir de verdad, fíate del intervalo de la diferencia; el
# solapamiento de los dos por separado es un buen vistazo rápido, no la sentencia
# final.

# %% [markdown]
# [title=Para saber más: el valor p, con mucho cuidado]
# Existe un número famoso —y tremendamente maltratado— que mide justo esto: el
# **valor p**. Responde a «si en realidad no hubiera ninguna diferencia, ¿qué
# probabilidad habría de ver una diferencia como la mía, o mayor, solo por azar?».
# Un valor p diminuto significa «el azar casi nunca haría esto»; uno grande, «el
# azar lo haría a menudo, no te emociones».

# %%
from scipy import stats
t_regg_resto = stats.ttest_ind(reggaeton, resto, equal_var=False)
t_regg_reggae = stats.ttest_ind(reggaeton, reggae, equal_var=False)
print("Reggaeton vs resto, valor p:", t_regg_resto.pvalue)
print("Reggaeton vs reggae, valor p:", round(t_regg_reggae.pvalue, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Reggaeton vs resto, valor p: 1.7709730357508282e-13
# Reggaeton vs reggae, valor p: 0.62
# ```
#
# </details>

# %% [markdown]
# El de reggaeton contra resto es un número con doce ceros detrás de la coma
# (azar casi imposible); el de reggaeton contra reggae es 0,62 (el azar lo haría seis
# de cada diez veces: nada que ver aquí). Encaja con lo que ya sabías por los
# márgenes. Y ahora, la advertencia, que es más importante que el número: **el
# valor p no te dice si tu resultado importa**, solo si es difícil de explicar por
# azar. Un valor p pequeñísimo con una diferencia ridícula (0,001 puntos entre
# millones de canciones) sigue siendo una diferencia ridícula. La costumbre de
# cortar en «p menor que 0,05 = verdad, mayor = mentira» ha hecho un daño enorme a la
# ciencia: convierte una duda continua en un sí/no falso. Tú usa el valor p como una
# pista más —junto al margen y al *tamaño* de la diferencia—, nunca como un
# oráculo. Un juez no adora un número; los pesa todos.

# %% [markdown]
# ## La victoria

# %% [markdown]
# Tienes todas las piezas: media y mediana, dispersión, el temblor del azar, el
# margen y la comparación honesta. Hora de juntarlas en una sola herramienta que
# conteste el encargo como lo haría un juez del dato. Vamos a escribir una función
# `compara` que reciba dos grupos y devuelva un veredicto completo: quién es
# más bailable, por cuánto, con qué margen —y, si el margen cruza el cero, la
# honradez de declarar que **no se puede decidir**—.

# %%
import numpy as np

def compara(grupo_a, grupo_b, nombre_a, nombre_b):
    dif = grupo_a.mean() - grupo_b.mean()
    error = np.sqrt(grupo_a.std()**2 / len(grupo_a)
                    + grupo_b.std()**2 / len(grupo_b))
    margen = 1.96 * error
    bajo, alto = dif - margen, dif + margen
    if bajo > 0:                       # el intervalo entero por encima de 0
        mas = nombre_a
    elif alto < 0:                     # el intervalo entero por debajo de 0
        mas = nombre_b
    else:                              # el cero cae dentro: no hay veredicto
        mas = "no se puede decidir"
    return {
        "mas_bailable": mas,
        "diferencia": round(float(dif), 2),
        "margen": round(float(margen), 2),
        "entre": (round(float(bajo), 2), round(float(alto), 2)),
    }

parte = compara(reggaeton, resto, "reggaeton", "resto")
for clave, valor in parte.items():
    print(clave, "->", valor)

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# mas_bailable -> reggaeton
# diferencia -> 0.19
# margen -> 0.03
# entre -> (0.16, 0.22)
# ```
#
# </details>

# %% [markdown]
# **Ahí está tu veredicto, y es de juez.** No dice «el reggaeton es
# más bailable» a secas —eso lo dice cualquiera—. Dice: el reggaeton es más
# bailable que el resto por 0,19 puntos de danceability de media, con un margen de
# solo 0,03, así que la diferencia real está entre 0,16 y 0,22. Como toda esa franja
# queda por encima de cero, la sentencia es firme: sí, el reggaeton es más bailable,
# sin lugar a la duda. Has contestado el encargo con las tres cosas que lo hacen
# honesto: cuánto, con qué margen y si es de fiar. Y lo mejor: la misma función, sin
# tocar una línea, sabría decirte «no se puede decidir» ante un caso dudoso. Eso
# —saber cuándo callar— es lo que de verdad te convierte en juez del dato.

# %% [markdown]
# [title=Para saber más: ¿0,19 es mucho? El tamaño importa]
# Tu veredicto dice que el reggaeton es más bailable por 0,19, de fiar. Pero «de
# fiar» no es lo mismo que «mucho», y conviene no confundirlos (será la trampa
# número cinco). Una forma de saber si 0,19 es una diferencia *grande* es
# compararla con lo que se mueven los datos por dentro: la desviación típica de las
# canciones de reggaeton rondaba 0,08, así que la diferencia entre géneros es
# **más del doble** de lo que varía un solo género por dentro. Eso es un
# abismo. Los estadísticos tienen medidas para esto —la más famosa divide la
# diferencia entre la dispersión y se llama *tamaño del efecto*—, pero la idea
# de fondo te cabe en la cabeza sin fórmula: una diferencia importa cuando es grande
# *comparada con lo que ya varían las cosas solas*. 0,19 sobre un temblor de
# 0,08 es enorme; 0,19 sobre un temblor de 5 sería un suspiro. Contexto, siempre
# contexto.

# %% [markdown]
# ### ¿Lo lograste?

# %% [markdown]
# Como en cada misión, no te fías de que «parece que va»: lo compruebas. Esta celda
# verifica de golpe las dos caras del oficio —que el caso claro se sentencia y que
# el caso dudoso se declara indeciso—. Si los tres guardianes callan, has vencido:

# %%
parte = compara(reggaeton, resto, "reggaeton", "resto")
assert parte["mas_bailable"] == "reggaeton", "Revisa el signo de la diferencia."
assert parte["entre"][0] > 0, "El margen debe quedar por encima de cero."

reggae = musica[musica["track_genre"] == "reggae"]["danceability"]
control = compara(reggaeton, reggae, "reggaeton", "reggae")
assert control["mas_bailable"] == "no se puede decidir", \
    "Reggaeton y reggae no se distinguen."

print("Lo lograste. Insignia desbloqueada: juez del dato.")

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Lo lograste. Insignia desbloqueada: juez del dato.
# ```
#
# </details>

# %% [markdown]
# Si ves ese mensaje, enhorabuena de las grandes: has aprendido a medir
# sin engañarte. Sabes resumir con honradez (media *y* mediana), medir la
# dispersión, reconocer que una diferencia puede ser azar, ponerle a cada número su
# margen y —lo más difícil— decidir cuándo una diferencia cuenta y cuándo hay
# que callarse. Te has ganado la insignia **juez del dato**. Si en cambio salta
# un aviso, no es un fracaso: es el guardián haciendo su trabajo. Casi siempre el
# fallo está en un signo (¿restaste al revés?) o en un margen; revísalo con calma y
# vuelve a probar. Nadie mira; solo tú y el problema.

# %% [markdown]
# ### La bitácora del analista

# %% [markdown]
# Abre tu bitácora —esa que arrancó en la Misión 1— y anota esta victoria, que
# es de las que marcan. Para la Misión 6, escribe al menos:

# %% [markdown]
# ## Sube de nivel: la mediana también juzga

# %% [markdown]
# La victoria la ganaste comparando **medias**. Pero acuérdate de la trampa del
# principio: la media se deja arrastrar por los valores locos. ¿Y si una canción con
# un dato roto —de esas que cazaste en la Misión 4, con la danceability disparada
# por un error— se colara en el reggaeton? Míralo:

# %%
regg_roto = list(reggaeton.values) + [5.0]   # una cancion con dato roto
print("Media original:", round(reggaeton.mean(), 2),
      " con el dato roto:", round(np.mean(regg_roto), 2))
print("Mediana original:", round(reggaeton.median(), 2),
      " con el dato roto:", round(np.median(regg_roto), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Media original: 0.77  con el dato roto: 0.91
# Mediana original: 0.8  con el dato roto: 0.8
# ```
#
# </details>

# %% [markdown]
# Un solo dato roto (5,0, imposible en una escala de 0 a 1) empujó la
# media de 0,77 a 0,91, mientras que la mediana no se movió (0,80). Es la lección de
# la mediana, ahora con datos de verdad: **resiste**. Por eso un analista
# cuidadoso, cuando sospecha que hay valores extremos, mira también la comparación
# de *medianas*, no solo la de medias. Si las dos dan el mismo veredicto —y
# aquí lo darían—, te fías el doble. Si discrepan, ahí hay un valor escondido que
# merece que lo investigues antes de sentenciar.

# %% [markdown]
# ### Otra comparación de verdad: reggaeton contra rock

# %% [markdown]
# Y ya que tienes la herramienta `compara` montada, dale otra pregunta que
# importa. Nuestro catálogo no es solo reggaeton: en el otro extremo del baile está
# el rock, todo guitarras y batería, más para mover la cabeza que la cintura. ¿De
# verdad es el reggaeton más bailable que el rock? Compáralos con la misma vara
# honesta:

# %%
rock = musica[musica["track_genre"] == "rock"]["danceability"]
print(compara(reggaeton, rock, "reggaeton", "rock"))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# {'mas_bailable': 'reggaeton', 'diferencia': 0.18, 'margen': 0.05, 'entre': (0.12, 0.23)}
# ```
#
# </details>

# %% [markdown]
# Veredicto: sí, el reggaeton es más bailable que el rock, por 0,18 de
# media, con la franja (0,12 a 0,23) entera por encima de cero —diferencia de
# fiar—. Ojo a la escala: aquí el margen (0,05) es mayor que el del encargo (0,03),
# porque el rock son solo 29 canciones y el «resto» eran 3321. Menos datos, más
# margen —pero la diferencia sigue siendo tan grande que el margen no la alcanza—.
# Eso es lo bonito del método: no necesitas siempre miles de datos, necesitas que la
# diferencia sea **más grande que su propia duda**.

# %% [markdown]
# ### Un caso más justo: reggaeton contra funk

# %% [markdown]
# Los dos casos anteriores eran cómodos: el resto y el rock, muy por debajo. El
# oficio de verdad está en los rivales de peso, los que no se ven a ojo. Aquí va uno:
# el funk nació para bailar —puro ritmo y bajo—. ¿Es el reggaeton *más*
# bailable que el funk? Antes de ejecutar, apuesta:

# %%
funk = musica[musica["track_genre"] == "funk"]["danceability"]
print(compara(reggaeton, funk, "reggaeton", "funk"))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# {'mas_bailable': 'reggaeton', 'diferencia': 0.08, 'margen': 0.07, 'entre': (0.02, 0.15)}
# ```
#
# </details>

# %% [markdown]
# Este sí que es interesante. El reggaeton es más bailable por 0,08\
# pero mira el margen: 0,07, casi tan grande como la propia diferencia. El intervalo
# va de 0,02 a 0,15; se queda por encima de cero —por poco—, así que la respuesta
# honrada es «sí, el reggaeton es un pelín más bailable que el funk, pero con mucha
# menos seguridad que contra el rock, y por un margen que casi lo roza». Un juez de
# verdad no da todas sus sentencias con la misma firmeza: la del resto era un mazazo;
# esta es un «sí, pero con la voz más baja». Y si cambiaras solo unas canciones o
# midieras otras 30, podría darse la vuelta. Saber graduar la confianza —no solo
# tenerla o no tenerla— es la señal de que ya piensas como un analista.

# %% [markdown]
# ### Comparar no solo medias: cuenta con margen

# %% [markdown]
# Hasta ahora comparabas *medias*. Pero a veces la pregunta es de contar, no de
# promediar: ¿cuántas canciones son *de fiesta* de verdad, tan bailables que
# nadie se queda sentado? Pongamos el listón en 0,7 de danceability. Esa cuenta
# también se puede comparar entre reggaeton y resto\ y también merece su
# margen, porque un porcentaje medido tiembla igual que una media. La cuenta buena es
# la *proporción* de canciones de fiesta, y su margen sale de una fórmula prima
# de la del intervalo de confianza:

# %%
import numpy as np

def de_fiesta(grupo, limite=0.7):
    alta = grupo > limite
    p = alta.mean()                          # proporcion de fiesta (0 a 1)
    margen = 1.96 * np.sqrt(p * (1 - p) / len(grupo))
    return 100 * p, 100 * margen

for nombre, g in [("Reggaeton", reggaeton), ("Resto", resto)]:
    p, m = de_fiesta(g)
    print(nombre, "-> de fiesta:", round(p, 1), "% +-", round(m, 1))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Reggaeton -> de fiesta: 76.7 % +- 15.1
# Resto -> de fiesta: 26.0 % +- 1.5
# ```
#
# </details>

# %% [markdown]
# Otra forma de contar la misma verdad, y contundente: en el reggaeton
# tres de cada cuatro canciones (76,7\,%) pasan del listón de fiesta; en el resto,
# una de cada cuatro (26,0\,%). Pero fíjate en el margen del reggaeton: 15,1,
# **enorme**. ¿Por qué? Porque solo son 30 canciones: con tan pocas, hasta un
# porcentaje baila mucho. El del resto ( 1,5) es diez veces más fino, porque
# son 3321. La próxima vez que leas «el 77\,% de tal cosa», sabrás preguntar lo de
# siempre: *¿de cuántos casos? ¿con qué margen?*.

# %% [markdown]
# ## Cinco maneras de engañarte (y cómo esquivarlas)

# %% [markdown]
# Ya eres juez del dato, pero un buen juez conoce los trucos de los tramposos
# —empezando por el tramposo que todos llevamos dentro cuando un resultado nos
# gusta demasiado—. Aquí tienes las cinco formas más comunes de engañarse con
# números. La buena noticia: ya sabes esquivar casi todas.

# %%
import numpy as np

rng = np.random.default_rng(2026)
pruebas = 1000
falsos = 0
for _ in range(pruebas):
    pot = rng.normal(0.58, 0.17, 60)         # sin diferencia real
    rng.shuffle(pot)
    a, b = pot[:30], pot[30:]
    dif = a.mean() - b.mean()
    error = np.sqrt(a.std(ddof=1)**2 / 30 + b.std(ddof=1)**2 / 30)
    if dif - 1.96 * error > 0 or dif + 1.96 * error < 0:
        falsos += 1                          # el intervalo NO toca el cero

print("Pruebas sin diferencia real:", pruebas)
print("Veces que 'salio diferencia':", falsos)
print("Porcentaje:", round(100 * falsos / pruebas, 1))


# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Pruebas sin diferencia real: 1000
# Veces que 'salio diferencia': 59
# Porcentaje: 5.9
# ```
#
# </details>

# %% [markdown]
# Cincuenta y nueve veces de mil —un 5,9\,%, casi el «uno de cada
# veinte» prometido— el azar fabricó una diferencia tan grande que su intervalo se
# saltó el cero. Ninguna era real; todas eran suerte. Ahora imagina a alguien que
# compara los 114 géneros entre sí (¡miles de parejas!) buscando «cuál es distinto»,
# y luego titula solo con el que le salió. Habrá encontrado un falso hallazgo casi
# con seguridad, y jurará que es verdad. El antídoto es de hierro: **decide qué
# vas a comparar antes de mirar los datos**, y desconfía del hallazgo que aparece
# después de mucho rebuscar. Buscar hasta que algo «salga» no es investigar: es
# engañarse con método.

# %% [markdown]
# ## El jefe de parte: un veredicto para cualquier pregunta

# %% [markdown]
# Hora de enfrentarte al **jefe de parte**, el miniproyecto que cierra la
# misión. El encargo del jefe es convertir tu `compara` en una herramienta de
# comunicar, no solo de calcular: una función que, dada una comparación, escupa una
# **frase** que cualquiera entienda —tu abuela, un periodista, tú dentro de
# un año—. Porque un veredicto que solo entiende quien lo calculó no sirve de
# nada. Reutiliza el diccionario que ya devuelve `compara` y tradúcelo a
# español:

# %%
def veredicto(grupo_a, grupo_b, nombre_a, nombre_b):
    r = compara(grupo_a, grupo_b, nombre_a, nombre_b)
    if r["mas_bailable"] == "no se puede decidir":
        return (f"No se puede decidir entre {nombre_a} y {nombre_b} "
                f"(diferencia {r['diferencia']}, margen {r['margen']}).")
    return (f"{r['mas_bailable'].capitalize()} es mas bailable, por "
            f"{abs(r['diferencia'])} de media (margen {r['margen']}; "
            f"entre {r['entre'][0]} y {r['entre'][1]}).")

print(veredicto(reggaeton, resto, "reggaeton", "resto"))
print(veredicto(reggaeton, reggae, "reggaeton", "reggae"))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Reggaeton es mas bailable, por 0.19 de media (margen 0.03; entre 0.16 y 0.22).
# No se puede decidir entre reggaeton y reggae (diferencia 0.01, margen 0.04).
# ```
#
# </details>

# %% [markdown]
# Mira lo que has fabricado: una sola función que, le eches lo que le
# eches, devuelve una frase honrada —con su cuánto, su margen y, cuando toca, la
# valentía de decir «no se puede decidir»—. Ya no es un cálculo: es un
# **juez portátil**. Le das dos grupos y te dicta sentencia en un español que
# no engaña a nadie. Eso es, en miniatura, el oficio entero de la misión.

# %% [markdown]
# ### ¿Lo lograste? (nivel jefe)

# %% [markdown]
# El jefe también se comprueba. Esta celda exige que las dos frases digan lo que
# deben —la firme para el reggaeton contra el resto, la prudente para reggaeton y
# reggae—:

# %%
f1 = veredicto(reggaeton, resto, "reggaeton", "resto")
f2 = veredicto(reggaeton, reggae, "reggaeton", "reggae")
assert "Reggaeton es mas bailable" in f1, "El reggaeton debe ganar."
assert "No se puede decidir" in f2, "Reggaeton y reggae no se distinguen."
print("Parte validado. Eres juez del dato.")

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Parte validado. Eres juez del dato.
# ```
#
# </details>

# %% [markdown]
# Dos frases, dos comprobaciones, un solo mensaje de victoria. Si los
# guardianes callan, tu juez portátil funciona: sentencia lo seguro y se muerde la
# lengua ante lo dudoso. No lo crees porque «parece bien»; lo sabes porque lo has
# comprobado. Ese es, otra vez, el oficio entero en miniatura.

# %% [markdown]
# ### El cuadro de tus sentencias

# %% [markdown]
# Antes de los retos, mira atrás. A lo largo de la misión has juzgado cuatro
# comparaciones con la misma vara honesta, y merece la pena verlas juntas en la
# tabla~(ver el libro: tab:m06-resumen): es el resumen de todo lo que sabes hacer ahora.

# %% [markdown]
# ## Retos: elige tu nivel
#
# ★ imprescindible · ★★ te reta · ★★★ es de jefe. Y en todos: **predice antes de ejecutar**.
#
# - **★** **Media contra valle.** Coge la lista `[0.71, 0.69, 0.70, 0.72, 0.15]` y calcula su media y su mediana. ¿Cuál representa mejor «una canción normal» de la lista? Explica en una frase por qué se separan tanto.
# - **★** **La mediana a mano.** Sin usar `np.median`, calcula la mediana de `[0.7, 0.3, 0.9, 0.1, 0.5]` ordenando y cogiendo el del medio. Luego compruébala con `np.median`. ¿Coinciden?
# - **★** **Rango de un género.** Toma un género cualquiera con `musica[musica["track_genre"] == "salsa"]["danceability"]` e imprime su valor máximo, su mínimo y el rango (la resta). ¿Cuánto varía lo bailable dentro de la salsa?
# - **★** **Mismo centro, distinta alma.** Inventa dos listas de cinco danceabilities con la *misma* media pero dispersiones muy distintas. Compruébalo con `np.mean` y `np.std`. Acabas de recrear las dos listas de reproducción.
# - **★★** **Latin contra latino.** Repite la comparación de la victoria, pero enfrentando el género `latin` contra `latino`. Antes de ejecutar, apuesta: ¿saldrá una diferencia de fiar o un «no se puede decidir»?
# - **★★** **El margen a mano.** Sin usar tu función `margen`, calcula el intervalo del reggaeton con la fórmula de la caja: `media +- 1.96 * desviacion / raiz(n)`. Debe darte 0,77 0,03. Si cuadra, has entendido de dónde sale el margen.
# - **★★** **Cuantas más, más fino.** Calcula el margen del reggaeton usando solo las primeras 10 canciones (`reggaeton.iloc[:10]`) y compáralo con el de las 30. ¿Cuánto se ensancha el margen al medir menos? Comprueba con tus manos la regla «más datos, menos duda».
# - **★★** **Fabrica azar.** Copia el experimento de las diez mil barajadas, pero cambia la semilla a `default_rng(7)`. ¿Cambia mucho la «diferencia típica por azar»? ¿Qué te dice eso sobre lo robusta que es la conclusión?
# - **★★** **¿Explícitas o no?** Separa el reggaeton en canciones explícitas y no explícitas (con la columna `explicit`) y pásalas por `compara`. ¿Se nota la diferencia de baile, o el margen se la traga?
# - **★★★** **El jefe: comparar medianas.** Escribe una versión de `compara` que use la *mediana* en vez de la media (el margen de una mediana se saca mejor con el bootstrap de la caja). Aplícala a reggaeton contra resto: ¿mismo veredicto? Si sí, tu conclusión es doblemente sólida.
# - **★★★** **El jefe: el margen por bootstrap.** Adapta el bootstrap de la caja para sacar el margen *de la diferencia* entre reggaeton y resto (remuestrea los dos grupos, resta sus medias, repite diez mil veces). Compara el intervalo que salga con el 0,19 0,03 de la fórmula. ¿Coinciden los dos caminos?
# - **★★★** **El jefe final: tu propio juicio.** Elige tú una pregunta comparativa sobre la música —¿es el trap más bailable que el rock?, ¿la música latina más alegre (`valence`) que el metal?, ¿el pop más popular que el jazz?—, prepara los dos grupos, pásalos por `veredicto` y escribe en tu bitácora la frase que salga, defendiéndola en dos líneas. Un juicio entero, de la pregunta a la sentencia.
#
# *Pistas y soluciones de la misión 6: en el apéndice del libro. Entra ahí **después** de intentarlo.*

# %% [markdown]
# *¿Te has atascado?* En el
# apéndice~(ver el libro: ap:sol-m06) tienes, para cada reto, primero una pista y solo
# después la solución. Pero el pacto es este: entra ahí *después* de
# haberlo intentado de verdad.

# %% [markdown]
# [title=Para saber más: la ley de los grandes números]
# ¿Por qué medir más afina la media? Detrás hay una ley preciosa, la *ley de
# los grandes números*: cuantos más datos promedias, más se acerca tu media al valor
# verdadero, y el azar de cada dato suelto se va cancelando. Es la razón de que
# n viva en el denominador del margen. Y tiene una hermana, el *teorema
# central del límite*, que explica el 1,96 mágico: cuando juntas muchos datos, sus
# medias se apilan formando la campana de Gauss, siempre, casi no importa la forma
# que tuvieran los datos de partida. Son dos de los resultados más hondos de toda la
# estadística, y ya los estás usando sin darte cuenta cada vez que llamas a tu
# función `margen`. El volumen adulto de esta colección los cuenta con calma;
# cuando quieras ir en serio, ese es el puente.

# %% [markdown]
# ## Tu caja de herramientas

# %% [markdown]
# Mira todo lo que sabes juzgar ahora y hace unas páginas no. Pégala en la bitácora
# y vuelve a ella cuando dudes ante dos números.

# %% [markdown]
# ## Cuando quieras ir en serio
