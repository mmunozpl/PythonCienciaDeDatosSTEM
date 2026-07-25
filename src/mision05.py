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
# # Misión 5 — Dibuja el sonido
#
# Cuaderno de la misión 5 de *Ciencia de Datos para futuros científicos*.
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
# Tienes en el cuaderno un catálogo entero de música: tres mil trescientas
# canciones con sus rasgos de sonido —lo bailable que es cada una, cuánta
# energía tiene, si es alegre o triste, su tempo, su duración—, ya descargadas
# (Misión 2), interrogadas (Misión 3) y limpias de averías (Misión 4). Es un
# tesoro\ y es ilegible. Nadie, por muy listo que sea, lee tres mil
# trescientas filas de números y «oye» algo. Los datos, en bruto, son mudos. Para
# que hablen hace falta darles una forma que el ojo entienda de un vistazo, y esa
# forma es un **gráfico**.

# %% [markdown]
# ## La herramienta

# %% [markdown]
# ### Recordatorio: qué tienes en las manos

# %% [markdown]
# Antes de dibujar nada, recuerda con qué trabajas. En la Misión 4 dejaste la
# música limpia y la guardaste en un fichero. Vuelve a cargarla en una celda —en
# Colab, con `pandas`, tu herramienta de la Misión 3—:

# %%
import pandas as pd

musica = pd.read_csv("musica.csv")   # el que limpiaste en la Mision 4
print(musica.shape)
print(list(musica.columns))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# (3351, 10)
# ['track_name', 'artists', 'track_genre', 'popularity',
#  'danceability', 'energy', 'valence', 'tempo', 'duration_ms',
#  'explicit']
# ```
#
# </details>

# %% [markdown]
# Tres mil trescientas filas y diez columnas. Cada fila es *una
# canción*, y las columnas te dicen todo sobre ella: su `track_name`
# (título) y sus `artists` (intérpretes), el `track_genre` (el
# género: pop, rock, jazz) y —las estrellas de esta misión— sus rasgos de
# sonido: la `popularity` (popularidad, de 0 a 100), la
# `danceability` (lo bailable que es, de 0 a 1), la `energy` (energía,
# de 0 a 1), el `valence` (lo alegre o positiva que suena, de 0 a 1), el
# `tempo` (pulsaciones por minuto), la `duration_ms` (duración en
# milisegundos) y `explicit` (si lleva lenguaje explícito, verdadero o
# falso). El catálogo trae ciento catorce géneros distintos; para comparar cómodo,
# elegimos un puñado de seis muy diferentes entre sí:

# %%
generos = ["pop", "rock", "classical", "hip-hop",
           "jazz", "reggaeton"]

# %% [markdown]
# Seis mundos de sonido: el pop de la radio, el rock de guitarras, la
# música clásica, el hip-hop, el jazz y el reggaeton. Guarda esa lista: la usarás
# en casi todas las figuras. Y una herramienta que ya conoces y que va a ser tu
# mejor amiga aquí: el `groupby` de la Misión 3, que agrupa las filas y
# resume cada grupo con un número. Con él sacamos, por ejemplo, la popularidad
# media de cada género:

# %%
hueco = musica[musica["track_genre"].isin(generos)]
print(hueco.groupby("track_genre")["popularity"].mean().round(1))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# track_genre
# classical    67.3
# hip-hop      87.1
# jazz         72.3
# pop          91.1
# reggaeton    89.2
# rock         87.2
# Name: popularity, dtype: float64
# ```
#
# </details>

# %% [markdown]
# Seis números, uno por género. Ya se intuye algo —el pop y el
# reggaeton pegan más fuerte que el jazz o la clásica—, pero seis cifras aún se
# leen a ojo. La gracia de un gráfico se nota cuando las cifras son muchas. Vamos a
# verlo.

# %% [markdown]
# ### Por qué un gráfico dice más que una tabla

# %% [markdown]
# Hagamos una prueba honesta, contigo de juez. Vamos a mirar cómo se relaciona la
# **popularidad** con la **energía**: la popularidad media de las
# canciones en cada nivel de energía, de las más apagadas (energía 0) a las más
# desatadas (energía 1), redondeando la energía a un decimal. Son solo once números
# —pocos—, y aun así vas a comprobar que en forma de tabla no dicen casi nada y
# en forma de dibujo lo cuentan todo. Y ojo, no te lo voy a contar yo: lo vas a
# *sentir* tú, que es muy distinto. Prepárate para notar el momento exacto en
# que un montón de cifras se convierte, de golpe, en una historia que entiendes.
# Ese chispazo —«ah, ya lo veo»— es la razón de ser de esta misión entera.

# %%
nivel = (musica["energy"] * 10).round() / 10   # energia a un decimal
perfil = musica.groupby(nivel)["popularity"].mean().round(1)
print(perfil.to_dict())

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# {0.0: 65.0, 0.1: 56.0, 0.2: 59.4, 0.3: 62.3, 0.4: 65.8, 0.5: 69.5,
#  0.6: 70.0, 0.7: 70.5, 0.8: 71.7, 0.9: 68.6, 1.0: 59.7}
# ```
#
# </details>

# %% [markdown]
# Léela con calma. ¿Ves el patrón? Cuesta, ¿verdad? Hay que ir número a
# número, recordar el anterior, comparar\ y aun así la forma no aparece. Tu
# cerebro no está hecho para leer tablas: está hecho para *ver*. La
# figura~(ver el libro: fig:m05-tabla) pone los mismos once números de dos maneras, la tabla
# a la izquierda y un gráfico de línea a la derecha, y la diferencia es brutal.

# %% [markdown]
# [title=Para saber más: por eso la tarta casi nunca gana]
# El famoso gráfico de tarta (*pie chart*) pide justo lo que peor hacemos:
# comparar ángulos de porciones. ¿La porción azul es mayor o menor que la naranja,
# si las dos rondan un cuarto del círculo? Hay que entornar los ojos. Las mismas
# cantidades en barras —posiciones sobre un eje— se comparan solas y, de
# regalo, se pueden ordenar. La tarta solo se defiende con dos o tres porciones muy
# dispares; en casi todo lo demás, gana la barra. No es una manía: es que el ojo
# mide mejor una longitud que un ángulo.

# %% [markdown]
# Que quede clara una cosa, para no coger manía a las tablas: la tabla no es el
# enemigo. Si lo que necesitas es *un valor exacto* —«¿cuánto marca
# exactamente la popularidad media a energía 0,5?»—, una tabla gana a cualquier
# gráfico, que te obligaría a estimar a ojo. Lo que pasa es que tabla y gráfico
# responden a preguntas distintas: la tabla es para **consultar** un número
# concreto; el gráfico, para **ver** una forma, una tendencia, una
# comparación. La torpeza está en confundirlas —soltar una tabla de cien filas
# cuando lo que querías era enseñar que la energía tiene un punto dulce—. La regla
# es fácil: si tu mensaje es «este valor exacto», tabla; si es «mira cómo cambia» o
# «mira cuál es mayor», gráfico. En esta misión casi siempre querrás lo segundo.

# %% [markdown]
# ### El lápiz de la máquina: matplotlib

# %% [markdown]
# La herramienta con la que Python dibuja se llama **matplotlib**. Nació en
# 2003, de la mano de un científico llamado John Hunter que quería hacer figuras
# de calidad sin salir de Python, y desde entonces es la base sobre la que se
# apoya casi todo lo demás. En Colab ya viene instalada; solo hay que llamarla. Su
# apodo de siempre es `plt`:

# %%
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot([1, 2, 3, 4], [10, 40, 25, 30])
ax.set_title("mi primer grafico")

# %% [markdown]
# Fíjate en la primera línea de dibujo, porque es la más importante de
# toda la biblioteca: `fig, ax = plt.subplots()`. Te devuelve dos cosas con
# nombre. La `fig` (de *figure*, «figura») es el **lienzo**
# entero, la hoja de papel. El `ax` (de *axes*, «ejes») es la
# **región donde de verdad se dibuja**, con sus ejes y su cuadrícula. A
# partir de ahí, todo lo que quieras pintar se lo pides al `ax` con un
# punto: `ax.plot(...)` traza una línea, `ax.bar(...)` unas barras,
# `ax.scatter(...)` una nube de puntos. Y las etiquetas, igual:
# `ax.set_title`, `ax.set_xlabel` (el rótulo del eje horizontal),
# `ax.set_ylabel` (el del vertical). Es siempre el mismo patrón, y cuando
# lo interiorizas dibujas cualquier cosa: *crea la pareja `fig, ax`;
# pide dibujos al `ax`; ponle etiquetas honradas*.

# %%
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(perfil.index, perfil.values)      # paso 1: los datos, sin mas

# %% [markdown]
# Ya se ve la curva, pero nadie sabría qué mide. Añade los rótulos de los
# ejes —sin ellos, un gráfico es un acertijo—:

# %%
ax.set_xlabel("energia (0 a 1)")          # paso 2: que mide cada eje
ax.set_ylabel("popularidad media")

# %% [markdown]
# Y, por último, un título que diga de qué va:

# %%
ax.set_title("Popularidad segun la energia")   # paso 3: el titulo

# %% [markdown]
# Tres pasos, tres micro-victorias. Esa costumbre —dibujar, mirar,
# añadir una cosa, volver a mirar— es como se trabaja de verdad, y es mil veces
# menos frustrante que pelearte con veinte órdenes a la vez sin saber cuál falló. Y
# un aviso: el rótulo de eje que falta es el error más común y más tonto de todos.
# No dejes nunca una figura sin decir qué mide cada eje y en qué unidades; una
# figura sin rótulos es un acertijo, no una respuesta.

# %% [markdown]
# [title=Para saber más: las dos caras de matplotlib]
# Por internet verás mucho código que dibuja con `plt.plot(...)`,
# `plt.title(...)`, sin crear ningún `ax`. Funciona: es la «cara
# rápida» de matplotlib, que dibuja sobre una figura invisible «la de ahora
# mismo». Es cómoda para un tanteo, pero se lía en cuanto tienes dos gráficos,
# porque nunca sabes sobre cuál está actuando cada orden. La forma con `fig,
# ax` que usamos aquí es la «cara ordenada»: cada gráfico tiene su nombre y no hay
# magia oculta. Aprende esta desde el principio y te ahorrarás muchos líos.

# %% [markdown]
# Guardar la figura de verdad. Un gráfico que solo se ve en la
# pantalla se pierde. Para quedártelo, guárdalo en un fichero con
# `fig.savefig`. Y aquí un consejo de profesional: guárdalo en
# **PDF**, no en foto.

# %%
fig.savefig("mi_grafico.pdf")   # vectorial: no pixela nunca

# %% [markdown]
# Un PDF es un dibujo *vectorial*: guarda las instrucciones («una
# línea de aquí a allá»), no una cuadrícula de puntitos como una foto. ¿La ventaja?
# Que puedes ampliarlo todo lo que quieras —imprimirlo en un póster— y nunca
# se ve pixelado. Una imagen `.png` está bien para pegar en un chat; un
# `.pdf` es lo que llevas a un informe serio. Y otra ventaja escondida, que
# enlaza con la regla sagrada de la Misión 1 —la reproducibilidad—: tu figura
# ya no es un fichero suelto que podrías perder, sino unas líneas de código que la
# vuelven a fabricar idéntica siempre que las ejecutes. La figura *es* código.

# %% [markdown]
# ### Elige el gráfico según la pregunta

# %% [markdown]
# Aquí está el secreto que separa a quien dibuja bien de quien dibuja al tuntún:
# **el gráfico lo elige la pregunta, no tu gusto**. Antes de tocar
# `matplotlib`, di en voz alta qué quieres saber, y la forma casi se elige
# sola. Estas son las cinco preguntas que cubren casi todo, con su gráfico:

# %% [markdown]
# ### Barras: ¿qué género es el más popular?

# %% [markdown]
# Primera pregunta, la más natural: *¿qué género es el más popular?*. Es un
# «¿cuál es mayor?» de manual, así que toca **barras**. Ya tienes la
# popularidad media de cada género; solo hay que dibujarla. Pero fíjate en las
# cuatro decisiones que convierten unas barras del montón en unas barras de
# analista, porque cada línea del código paga una de ellas.

# %%
med = hueco.groupby("track_genre")["popularity"].mean().round(1)
med = med.sort_values()              # 1) ORDENAR por valor

colores = ["#8a8a8a"] * len(med)     # 2) todo en gris...
colores[-1] = "#D55E00"              #    ...y el mejor, resaltado

fig, ax = plt.subplots(figsize=(5.6, 3.2))
ax.barh(range(len(med)), med.values, color=colores)  # barras horizontales
ax.set_yticks(range(len(med)))
ax.set_yticklabels(med.index)
ax.set_xlim(0, 100)                  # 3) el eje EMPIEZA EN CERO
ax.axvline(67.8, color="#1a1a1a", ls=":")   # 4) media del catalogo
ax.set_xlabel("popularidad media (0-100)")
fig.savefig("mis05_barras.pdf")

print("El genero mas popular es", med.idxmax(), "con", med.max())

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# El genero mas popular es pop con 91.1
# ```
#
# </details>

# %% [markdown]
# El resultado es la figura~(ver el libro: fig:m05-barras). Cada una de las cuatro
# decisiones importa. **(1) Ordenar por valor**: unas barras desordenadas
# obligan a saltar arriba y abajo; ordenadas, el ranking se lee solo. **(2)
# Resaltar**: pintamos todo de gris apagado y solo la barra que importa —la
# mejor— de color; así la mirada va directa. Ese es el buen uso del color, que la
# ciencia de antes situó como mal medidor pero es un señalador insuperable.
# **(3) El eje empieza en cero**, y esto es sagrado con las barras —ahora
# verás por qué—. Y **(4) una línea de referencia**: la raya de puntos marca
# la popularidad media de todo el catálogo (67,8), y sin esa referencia las cifras
# flotan; con ella, se ve de golpe que el pop, el reggaeton, el rock y el hip-hop
# están muy por encima de la media, el jazz algo por encima, y la clásica justo en
# ella.

# %% [markdown]
# [title=Para saber más: barras tumbadas o de pie]
# Usamos `ax.barh` —la hache es de *horizontal*— para tumbar las
# barras, y no fue capricho. Con barras horizontales, los nombres de los géneros se
# escriben *en horizontal* a la izquierda, cómodos de leer; con barras
# verticales (`ax.bar`), esos nombres largos se amontonan debajo y hay que
# girarlos de lado, incómodos. La regla práctica: si tus categorías tienen nombres
# largos o son muchas, túmbalas con `barh`; si son pocas y cortas (dos, tres
# palabras de una sílaba), déjalas de pie con `bar`. Pequeña decisión, gran
# diferencia en lo legible que queda.

# %% [markdown]
# ### No engañar: el factor de mentira

# %% [markdown]
# Coge esas dos barras casi iguales —rock 87,2 y hip-hop 87,1— y voy a
# enseñarte a hacer que *parezcan* completamente distintas sin cambiar ni un
# dato. El truco más viejo y más sucio de los gráficos: mover el punto donde
# empieza el eje. La figura~(ver el libro: fig:m05-mentira) lo hace con las dos mismas barras.

# %%
dos = med.loc[["hip-hop", "rock"]]   # 87.1 y 87.2

fig, (mal, bien) = plt.subplots(1, 2, figsize=(6.4, 3.0))
mal.bar(dos.index, dos.values, color=["#8a8a8a", "#D55E00"])
mal.set_ylim(87.0, 87.3)             # eje TRAMPOSO: no empieza en cero
mal.set_title("Eje tramposo")

bien.bar(dos.index, dos.values, color=["#8a8a8a", "#D55E00"])
bien.set_ylim(0, 100)                # eje HONRADO: empieza en cero
bien.set_title("Eje honrado")
fig.savefig("mis05_liefactor.pdf")

# %% [markdown]
# figure[ht]
# mis05_liefactor
# **El mismo dato, dos mensajes opuestos.**
# Hip-hop (87,1) y rock (87,2), una diferencia real de una décima. A la izquierda,
# con el eje arrancado en 87,0, una barra parece el doble que la otra: pura
# mentira. A la derecha, con el eje en cero, la verdad: son casi idénticas. Solo
# cambia dónde empieza el eje. Figura `mis05_liefactor`.

# %% [markdown]
# [title=Para saber más: la excepción de las líneas]
# ¿Y en un gráfico de líneas, también hay que empezar en cero? Aquí hay un matiz
# bonito. En una línea, el valor lo lleva la *posición* del punto, no una
# longitud desde la base. Si una serie oscila entre 56 y 72, dibujarla sobre un eje
# de 0 a 100 la aplasta en una raya casi plana y no ves la loma. Ahí es
# *legítimo* acercar la lupa y empezar el eje cerca de los datos —con una
# condición: decirlo con honradez, con el eje bien etiquetado—. La regla del cero
# es de las barras (que miden con longitudes), no de las líneas (que miden con
# posiciones). Saber cuándo aplicar una regla y cuándo no es lo que distingue a un
# experto de quien solo repite normas.

# %% [markdown]
# ### La letra pequeña: el pie de figura

# %% [markdown]
# Debajo de cada figura de este libro hay un párrafo en letra pequeña —el
# **pie de figura**— que casi nadie lee del todo y que, sin embargo, es lo
# que separa un gráfico serio de un dibujo cualquiera de internet. El pie honrado
# contesta a tres preguntas mudas que cualquier lector espabilado se hace:
# *¿qué estoy viendo?*, *¿de dónde salen estos números?* y *¿en qué
# unidades?*. Un gráfico sin pie —o con un pie que solo repite el título— te
# pide que te lo creas por las buenas, y un analista no pide fe: ofrece pruebas.

# %% [markdown]
# ### Colores que todo el mundo pueda ver

# %% [markdown]
# Un gráfico honrado también tiene que poder *leerse*, y aquí hay algo que casi
# nadie te cuenta: no todos vemos los colores igual. Alrededor de **una de
# cada doce personas** —sobre todo chicos— tiene algún tipo de daltonismo, y
# la confusión más común es entre el **rojo y el verde**. Piénsalo: si haces
# un gráfico donde «lo malo» es rojo y «lo bueno» es verde, hay un compañero de
# clase de cada dos aulas que no distingue tu mensaje. No es un detalle: es dejar
# gente fuera.

# %%
AZUL      = "#0072B2"   # el azul del libro
BERMELLON = "#D55E00"   # el naranja-rojizo para resaltar
VERDE     = "#009E73"
NARANJA   = "#E69F00"
GRIS      = "#8a8a8a"   # para lo que quieres atenuar

# %% [markdown]
# Esos códigos raros que empiezan por almohadilla son colores en
# formato *hexadecimal*: una receta de cuánto rojo, verde y azul lleva cada
# uno. No hace falta que los entiendas; basta con copiarlos. Fíjate en que en la
# figura de las barras usamos justo el bermellón de esta paleta para resaltar y el
# gris para atenuar. Además de elegir bien el color, hay una segunda regla de oro:
# **que el color nunca sea la única pista**. Si distingues dos líneas solo por
# el color, quien no vea ese color se pierde; pero si además una es continua y la
# otra de puntos, o una lleva círculos y la otra cuadrados, el gráfico se lee
# igual. Se llama *doble codificación*, y es de puro sentido común: da la
# misma información por dos caminos, y así no dejas a nadie atrás.

# %% [markdown]
# [title=Para saber más: el mito de los colores por defecto]
# Es tentador pensar «matplotlib ya elige colores bonitos, ¿para qué complicarme?».
# Cuidado: los colores que matplotlib pone por defecto a cada serie *no* son
# seguros para el daltonismo. Hay una buena noticia, eso sí: para los mapas de
# calor, el degradado por defecto de matplotlib —se llama `viridis`, del
# morado al amarillo— sí está diseñado para verse bien con daltonismo y hasta en
# blanco y negro. Por eso lo usarás en tu mapa final. Pero para las barras y las
# líneas, elige tú los colores a mano, con Okabe-Ito. Un buen dibujante no confía
# en lo que viene por defecto: decide.

# %% [markdown]
# [title=Para saber más: el texto alternativo]
# Hay un canal de accesibilidad que no se ve en el papel pero es decisivo en la
# web: el **texto alternativo** (*alt text*), la descripción que un lector
# de pantalla lee en voz alta a una persona ciega. Para quien no ve la imagen, un
# gráfico sin texto alternativo sencillamente *no existe*. Y el descuido es la
# norma: un estudio de cien mil cuadernos halló que el 99,8\,% de las figuras
# hechas con código no lo tenían. Cuando publiques una figura en la web, escríbele
# una frase que cuente lo que se ve —«la popularidad dibuja una loma: sube con la
# energía hasta un punto dulce y luego cae»—. No cuesta nada y no deja fuera a
# nadie. La honradez de un gráfico también es esto: que pueda llegarle a todo el
# mundo.

# %% [markdown]
# ### Líneas: la loma de la energía

# %% [markdown]
# Segunda pregunta: *¿cómo cambia la popularidad a lo largo del rango de
# energía?*. Es un «¿cómo cambia a lo largo de un rango?», así que toca una
# **línea**. Ya la viste asomar en la figura~(ver el libro: fig:m05-tabla); ahora la
# dibujas tú, con nombre y etiquetas. La línea es la forma natural de un rango
# continuo porque une cada nivel con el siguiente y te deja recorrerlo de izquierda
# a derecha, de menos energía a más.

# %%
nivel = (musica["energy"] * 10).round() / 10
perfil = musica.groupby(nivel)["popularity"].mean()

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(perfil.index, perfil.values, color="#0072B2", marker="o")
ax.set_xlabel("energia (0 a 1)")
ax.set_ylabel("popularidad media")
ax.set_title("La loma de la energia")

print("Cima:", perfil.idxmax(), "con", round(perfil.max(), 1))
print("Valle:", perfil.idxmin(), "con", round(perfil.min(), 1))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Cima: 0.8 con 71.7
# Valle: 0.1 con 56.0
# ```
#
# </details>

# %% [markdown]
# Ahí está la loma: la cima está en energía 0,8, con 71,7 de popularidad
# media, y el valle en energía 0,1, con 56,0. Ni las canciones apagadas ni las
# pasadísimas de vueltas triunfan tanto como las de energía media-alta. Una
# **regla importante** de las líneas: aquí el eje horizontal tiene un orden
# natural —de menos energía a más— y jamás lo reordenes por valor. A las barras
# las ordenábamos por tamaño para leer el ranking; un rango continuo, en cambio,
# tiene un orden sagrado —el de menos a más— y reordenarlo por valor destruiría
# lo único que el eje horizontal tiene que contar. El 0,7 va antes que el 0,8
# porque tiene menos energía; punto.

# %% [markdown]
# ### Dispersión: cuanto más bailable, más alegre

# %% [markdown]
# Tercera pregunta: *¿van juntas dos cosas?*. Tienes en los datos, para cada
# canción, lo bailable que es (`danceability`) y lo alegre que suena
# (`valence`). ¿Se relacionan? Para eso está el gráfico de
# **dispersión**: cada canción es un punto, con la bailabilidad en el eje
# horizontal y la alegría en el vertical. No hay forma más directa de mirar una
# relación —posición contra posición— y el ojo lee de un vistazo si la nube
# sube, baja o no va a ninguna parte.

# %%
muestra = musica.sample(1500, random_state=42)   # 1500 al azar

fig, ax = plt.subplots(figsize=(5.4, 3.5))
ax.scatter(muestra["danceability"], muestra["valence"],
           color="#0072B2", alpha=0.25)   # alpha: puntos translucidos
ax.set_xlabel("bailabilidad (0 a 1)")
ax.set_ylabel("alegria (0 a 1)")
fig.savefig("mis05_dispersion.pdf")

r = musica["valence"].corr(musica["danceability"])
print("Relacion (r):", round(r, 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Relacion (r): 0.48
# ```
#
# </details>

# %% [markdown]
# La figura~(ver el libro: fig:m05-dispersion) muestra la nube, y sube de
# izquierda a derecha: **cuanto más bailable, más alegre**. Tiene todo el
# sentido —una canción hecha para bailar suele sonar positiva y luminosa; una
# lenta y sombría, ni se baila ni levanta el ánimo—. Ese `r = 0,48` que
# imprimimos es el *coeficiente de correlación*, un número entre -1 y +1
# que resume la nube: cerca de 0, no hay relación; cerca de +1, cuando una sube
# la otra sube con fuerza (nuestro caso); cerca de -1, cuando una sube la otra
# baja. Pero —y esto es oro— el número nunca sustituye al dibujo: solo mirando
# la nube ves si es una banda apretada o una niebla dispersa, algo que el 0,48
# por sí solo no te cuenta.

# %% [markdown]
# [title=Para saber más: el número miente, el dibujo no]
# Hay un ejemplo famosísimo entre los que enseñan estadística, el «cuarteto de
# Anscombe»: cuatro nubes de puntos completamente distintas —una casi recta, una
# curva, una con un solo punto disparado— que tienen *exactamente* la misma
# media, la misma dispersión y la misma correlación. Si solo miras los números,
# parecen gemelas; en cuanto las dibujas, no se parecen en nada. La moraleja es la
# médula de esta misión: un resumen numérico puede esconder formas radicalmente
# distintas, y por eso hay que *mirar* los datos, no solo calcular con ellos.
# El r = 0,48 te avisa de que hay relación; solo la nube te dice de qué clase.

# %% [markdown]
# figure[ht]
# mis05_dispersion
# **Cuanto más bailable, más alegre.**
# Cada punto es una canción: su bailabilidad y su alegría. La nube sube hacia la
# derecha —más bailable, más positiva—, con una correlación de r = 0,48.
# Los puntos son translúcidos (`alpha`) para que se vea la densidad donde se
# amontonan. Datos: `musica.csv`, muestra de 1500 con semilla 42. Figura
# `mis05_dispersion`.

# %% [markdown]
# ### La forma de los datos: el histograma

# %% [markdown]
# Queda una quinta pregunta, más callada pero de las que un analista se hace antes
# que ninguna: *¿cómo se reparte una sola columna?*. No «¿cuál es la media?»
# —eso es un número solo— sino algo más rico: ¿son casi todas las canciones
# parecidas de populares, o hay de todo?, ¿la mayoría pega fuerte con algún caso
# flojo de vez en cuando, o está todo repartido por igual? Un promedio esconde eso;
# para verlo hace falta un **histograma**. La idea es cortar el rango de
# valores en tramos —en inglés los llaman *bins*, «cajones»— y contar
# cuántas canciones caen en cada tramo. La altura de cada barra es ese recuento:
# cuántas canciones marcaron una popularidad de ese pelo.

# %%
fig, ax = plt.subplots(figsize=(5.6, 3.4))
ax.hist(musica["popularity"], bins=30, color="#0072B2",
        edgecolor="white")
ax.axvline(80, color="#1a1a1a", ls=":")     # umbral de "muy popular"
ax.set_xlabel("popularidad (0-100)")
ax.set_ylabel("n de canciones")
fig.savefig("mis05_histograma.pdf")

grandes = (musica["popularity"] >= 80).sum()
print("Canciones muy populares (>=80):", grandes)
print("Porcentaje del catalogo:",
      round(100 * (musica["popularity"] >= 80).mean(), 1))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Canciones muy populares (>=80): 732
# Porcentaje del catalogo: 21.8
# ```
#
# </details>

# %% [markdown]
# La figura~(ver el libro: fig:m05-histograma) enseña la forma, y cuenta una
# historia que ninguna media contaría. El montón de canciones se apila a la
# derecha, en valores altos —lo normal es que ronden los 70-80 de popularidad—,
# y desde ahí baja una **cola larga** hacia la izquierda, cada vez más flaca,
# hasta algún caso raro que apenas llega a 12. Es lo que se llama una distribución
# *sesgada*: no es simétrica como una campana, sino que tiene un lado corto y
# otro largo. Recuerda que este catálogo son las treinta canciones más populares de
# cada género, así que casi todas pegan fuerte: el 21,8\,% pasa de 80 —el club de
# los grandes éxitos—, pero esa cola de la izquierda esconde un puñado de temas
# que, aun siendo lo más sonado de su género, no arrancaron. Un histograma te
# enseña a la vez lo normal y lo excepcional, y por eso es la primera figura que un
# analista dibuja de cualquier columna nueva: para saber con qué clase de dato está
# tratando antes de calcular nada.

# %% [markdown]
# [title=Para saber más: cuántos cajones]
# El `bins=30` decide en cuántos tramos se parte el rango, y no es un
# detalle inocente. Con *pocos* cajones (`bins=5`) la figura sale a
# brochazos y esconde la forma; con *demasiados* (`bins=200`) cada
# barra tiene cuatro canciones y todo es ruido dentado. La buena elección enseña la
# forma sin inventar picos: para miles de datos, entre 20 y 50 cajones suele ir
# bien. Prueba a cambiar el número y mira cómo respira el histograma —es la mejor
# manera de cogerle el punto—.

# %% [markdown]
# ### Los cuatro reflejos del dibujante honrado

# %% [markdown]
# Antes de la victoria, para y repasa. Has aprendido cinco formas —barras,
# líneas, dispersión, mapa de calor e histograma— y, mezcladas entre ellas,
# cuatro reglas de honradez que valen para *todas* y que quiero que se te
# queden como reflejos, cosas que hagas sin pensar. Son estas:

# %% [markdown]
# ## La victoria

# %% [markdown]
# Tienes ya las cuatro formas —barras, líneas, dispersión y, en un momento, el
# mapa— y las cuatro reglas de honradez. Toca cobrar el primer trofeo: una
# **figura del sonido** que retrate a los géneros por sus dos caras, la que
# pide tu encargo: la **popularidad** y la **energía**. La haremos con
# dos paneles en un mismo lienzo, porque un género tiene *dos* caras y merecen
# verse juntas.

# %%
porpop = hueco.groupby("track_genre")["popularity"].mean().sort_values()
porene = hueco.groupby("track_genre")["energy"].mean().sort_values()

fig, (izq, der) = plt.subplots(1, 2, figsize=(7, 3.1))

izq.barh(range(len(porpop)), porpop.values, color="#0072B2")
izq.set_yticks(range(len(porpop)))
izq.set_yticklabels(porpop.index)
izq.set_title("Por popularidad")
izq.set_xlabel("popularidad media (0-100)")

der.barh(range(len(porene)), porene.values, color="#D55E00")
der.set_yticks(range(len(porene)))
der.set_yticklabels(porene.index)
der.set_title("Por energia")
der.set_xlabel("energia media (0 a 1)")

fig.tight_layout()
fig.savefig("mis05_victoria.pdf")

print("Genero mas popular:", porpop.idxmax(), round(porpop.max(), 1))
print("Genero mas energico:", porene.idxmax(), round(porene.max(), 2))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Genero mas popular: pop 91.1
# Genero mas energico: rock 0.7
# ```
#
# </details>

# %% [markdown]
# Ahí la tienes, la figura~(ver el libro: fig:m05-victoria): cada género por sus
# dos caras. A la izquierda, la popularidad: manda el **pop** (91,1), seguido
# del reggaeton y, empatados, rock y hip-hop; abajo, jazz y clásica. A la derecha,
# la energía, y ¡mira cómo cambia el orden!: ahora el rey es el **rock**
# (0,70), la clásica se queda en el sótano (0,14, un tema de piano no te desata) y
# el pop, tan popular, es solo intermedio en energía. Lo interesante es justo eso:
# el género más popular no es el más enérgico. Popularidad y energía cuentan
# historias distintas, y por eso pintamos las dos. La única constante es la
# clásica: la menos popular *y* la menos enérgica de las seis.

# %% [markdown]
# [title=Para saber más: subplots, una rejilla de ejes]
# La orden `plt.subplots(1, 2)` pide *una* fila y *dos* columnas de
# ejes, y por eso pudimos desempaquetar la pareja `izq, der`. Cambiando esos
# dos números pides la rejilla que quieras: `plt.subplots(2, 2)` da cuatro
# paneles (dos filas, dos columnas), y entonces te devuelve una tabla de ejes que se
# recorre con dos índices, `ax[0][1]`. Es como tener varias hojas de dibujo
# en el mismo folio. Ojo a un detalle que pilla a todo el mundo: `plt.subplots()`
# a secas, sin números, devuelve un *único* `ax` pelado, no una lista de
# uno; en cuanto pides varios, devuelve la colección. Con esa orden montarás, en los
# retos, el cuadro de mando de cuatro paneles del sonido.

# %% [markdown]
# ### ¿Lo lograste?

# %% [markdown]
# Como en cada misión, no te fías de que «parece que salió»: lo compruebas. La
# orden `assert` de la Misión 1 vuelve a hacer de guardián. Esta celda
# recalcula las dos caras, comprueba que el más popular es el pop y el más enérgico
# el rock y, si todo cuadra, confirma que la figura quedó bien guardada:

# %%
import os

porpop = hueco.groupby("track_genre")["popularity"].mean()
porene = hueco.groupby("track_genre")["energy"].mean()
assert porpop.idxmax() == "pop", "Casi: revisa el groupby de popularidad."
assert porene.idxmax() == "rock", "Casi: el mas energico deberia ser rock."
assert os.path.exists("mis05_victoria.pdf"), "Falta el PDF; ejecutala arriba."
print("Lo lograste. Figura del sonido guardada.")

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Lo lograste. Figura del sonido guardada.
# ```
#
# </details>

# %% [markdown]
# Si ves ese mensaje y tienes el PDF en tu carpeta, has fabricado tu
# primera figura de datos reales, de principio a fin: cargar, agrupar, dibujar,
# comprobar y guardar. La mitad de la insignia **cartógrafo del sonido** ya es
# tuya. Falta el mapa, que es el jefe.

# %% [markdown]
# ### La bitácora del analista

# %% [markdown]
# Abre la bitácora que empezaste en la Misión 1 —esa celda de texto al final del
# cuaderno— y anota lo de hoy. Un cartógrafo guarda sus mapas, pero también el
# camino que los dibujó. Para la Misión 5, apunta al menos:

# %% [markdown]
# ## Sube de nivel: dos rasgos, dos líneas

# %% [markdown]
# Una línea cuenta una historia; **dos líneas comparadas cuentan un
# argumento**. Ya viste que la popularidad hace una loma con la energía. Pregunta
# nueva: cuando sube la energía, ¿qué le pasa a la *bailabilidad* y a la
# *alegría*? ¿Suben las dos igual? ¿Va una siempre por delante de la otra?
# Para responderlo, dibujamos las dos líneas *en el mismo lienzo*, una encima
# de otra, y las comparamos punto a punto —las dos contra el mismo eje de
# energía—:

# %%
nivel = (musica["energy"] * 10).round() / 10
baile   = musica.groupby(nivel)["danceability"].mean()
alegria = musica.groupby(nivel)["valence"].mean()

fig, ax = plt.subplots(figsize=(6.2, 3.5))
ax.plot(baile.index, baile.values, color="#0072B2",
        marker="o", ls="-",  label="bailabilidad")
ax.plot(alegria.index, alegria.values, color="#D55E00",
        marker="s", ls="--", label="alegria")
ax.set_xlabel("energia (0 a 1)")
ax.set_ylabel("valor medio (0 a 1)")
ax.legend()
fig.savefig("mis05_comparacion.pdf")

print("Bailabilidad max:", round(baile.max(), 2), "en energia", baile.idxmax())
print("Alegria max:", round(alegria.max(), 2), "en energia", alegria.idxmax())

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Bailabilidad max: 0.64 en energia 0.7
# Alegria max: 0.59 en energia 0.8
# ```
#
# </details>

# %% [markdown]
# La figura~(ver el libro: fig:m05-comparacion) pone las dos historias juntas, y
# ahora sí se lee el argumento entero. Las dos líneas tienen la *misma forma*
# —suben con la energía hasta una loma y luego caen un poco—, pero la de la
# bailabilidad va siempre por encima de la de la alegría: en todo el rango, la
# música es más bailable que alegre. La bailabilidad llega a su cima antes (energía
# 0,7, con 0,64) y la alegría un pelín después (energía 0,8, con 0,59). Traducido:
# *la energía empuja el cuerpo y el ánimo a la vez, pero antes las ganas de
# bailar que la sonrisa*. Eso ni un número solo ni una línea sola podían enseñarlo;
# hacían falta las dos líneas, comparadas.

# %% [markdown]
# ## Sube de nivel: ¿gustan más las explícitas?

# %% [markdown]
# Ya sabes comparar rasgos; comparemos ahora *dos grupos de canciones*. Tienes
# en los datos una columna `explicit` que vale verdadero si la canción lleva
# lenguaje explícito y falso si no. La pregunta —*¿gustan más las
# explícitas?*— se responde con el `groupby` de siempre, porque comparar,
# como dijimos, es restar y mirar:

# %%
media_grupo = musica.groupby("explicit")["popularity"].mean()
print(media_grupo.round(1))
diferencia = media_grupo[True] - media_grupo[False]
print("Diferencia explicitas - limpias:", round(diferencia, 1))

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# explicit
# False    66.8
# True     74.8
# Name: popularity, dtype: float64
# Diferencia explicitas - limpias: 8.0
# ```
#
# </details>

# %% [markdown]
# Ahí está: las canciones limpias marcan 66,8 de popularidad media y las
# explícitas suben a 74,8, ocho puntos más. Y si afinas por género —y de paso
# recuperas el truco de dibujar con caracteres de la Misión 1, que aquí, como
# adelanto del mapa, todavía sirve—, ves el ranking de un vistazo:

# %%
orden = hueco.groupby("track_genre")["popularity"].mean().round(1)
orden = orden.sort_values(ascending=False)
for g, v in orden.items():
    print(g, "#" * int(v / 3), v)   # cada # vale unos 3 puntos

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# pop ############################## 91.1
# reggaeton ############################# 89.2
# rock ############################# 87.2
# hip-hop ############################# 87.1
# jazz ######################## 72.3
# classical ###################### 67.3
# ```
#
# </details>

# %% [markdown]
# Las barras de texto dejan clarísimo el escalón: pop, reggaeton, rock y
# hip-hop, casi clavados arriba; jazz y clásica, un buen trecho por debajo. Ahora
# bien, aquí un cartógrafo honrado se muerde la lengua antes de titular. Esa
# diferencia de 8 puntos entre explícitas y limpias *parece* grande\
# ¿pero lo es de verdad, o es que las explícitas se concentran en géneros ya muy
# populares como el reggaeton y el hip-hop? Un solo número no basta para saberlo.
# Separar el efecto de una cosa del de otra que va pegada a ella es, justamente, el
# oficio de la Misión 6. Por ahora quédate con la destreza: comparar dos grupos es
# agruparlos, restar sus medias y *dibujar* la diferencia para verla.

# %% [markdown]
# ## El mapa: cruza dos ejes a la vez

# %% [markdown]
# Queda la cuarta pregunta, la más ambiciosa: *¿qué pasa cuando cruzas dos
# cosas a la vez?*. Hasta ahora mirabas la popularidad por género *o* un rasgo
# por su cuenta, por separado. Pero, ¿y si cada género tuviera su rasgo fuerte
# distinto? ¿Y si uno fuera muy bailable pero poco enérgico, y otro al revés? Una
# barra no puede enseñar eso: necesitas ver **género y rasgo a la vez**, las
# dos dimensiones cruzadas. Para eso está el **mapa de calor**
# (*heatmap*): una rejilla donde cada casilla —un género, un rasgo— se
# pinta de un color según su valor. Es, literalmente, un mapa del sonido.

# %% [markdown]
# [title=Para saber más: por qué viridis y no el arcoíris]
# El degradado arcoíris (rojo-amarillo-verde-azul) parece la elección natural para
# un mapa de calor, y es una trampa. Tiene dos defectos graves. Uno: su banda
# amarilla es tan luminosa que el ojo ve un «borde» donde el dato no cambia nada,
# inventando escalones falsos. Dos: al mezclar rojos y verdes, se desmorona para
# quien tiene daltonismo y se vuelve papilla en blanco y negro. `viridis` se
# diseñó justo para arreglar esto: sube de brillo de forma pareja, así que pasos
# iguales de dato se ven como pasos iguales de color, y conserva su orden para
# todo el mundo. Cuando dudes con un mapa de calor, `viridis`.

# %% [markdown]
# ## El jefe de parte: el mapa del sonido de los géneros

# %% [markdown]
# Hora de enfrentarte al **jefe de parte**, el miniproyecto que corona la
# misión. El encargo del jefe es el trofeo mayor: dibujar el **mapa del
# sonido**, una rejilla que cruce ocho géneros con cuatro rasgos y pinte cada
# casilla con su valor medio. Un solo golpe de vista tendrá que contar la
# **huella** de cada género: cómo de popular, bailable, enérgico y alegre es.

# %%
import matplotlib.pyplot as plt

rasgos = ["popularity", "danceability", "energy", "valence"]
generos8 = ["classical", "ambient", "jazz", "pop",
            "hip-hop", "reggaeton", "rock", "metal"]

# tabla de doble entrada: una fila por genero, una columna por rasgo
huella = musica[musica["track_genre"].isin(generos8)]
huella = huella.groupby("track_genre")[rasgos].mean()
huella = huella.reindex(generos8)          # ordenados de menos a mas energia
huella["popularity"] = huella["popularity"] / 100   # a la escala 0-1
print("Forma de la tabla:", huella.shape)

fig, ax = plt.subplots(figsize=(6.4, 3.4))
im = ax.imshow(huella.values, aspect="auto", cmap="viridis")  # pintar
ax.set_yticks(range(len(generos8)))
ax.set_yticklabels(generos8)
ax.set_xticks(range(len(rasgos)))
ax.set_xticklabels(["popularidad", "baile", "energia", "alegria"])
fig.colorbar(im, ax=ax, label="valor (0 a 1)")   # la barra de color
fig.tight_layout()
fig.savefig("mis05_mapa.pdf")

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Forma de la tabla: (8, 4)
# ```
#
# </details>

# %% [markdown]
# Ocho filas, cuatro columnas: treinta y dos casillas, cada una un rasgo
# medio de un género. La orden `ax.imshow` las pinta según su valor con el
# degradado `viridis`, y —no lo olvides nunca— `fig.colorbar`
# añade la **barra de color**, esa leyenda a la derecha que traduce cada tono a
# su número. Un mapa de calor sin barra de color es una decoración, no una
# medición: nadie sabría si el amarillo es 0,1 o es 0,9. El resultado es la
# figura~(ver el libro: fig:m05-mapa), y es tu obra maestra.

# %% [markdown]
# ### ¿Lo lograste? (nivel jefe)

# %% [markdown]
# El jefe también se comprueba, y con dos guardianes: que la tabla tenga la forma
# correcta y que el género más popular sea el que debe ser. Si los dos callan, has
# vencido:

# %%
huella = musica[musica["track_genre"].isin(generos8)]
huella = huella.groupby("track_genre")[rasgos].mean()
assert huella.shape == (8, 4), "La tabla deberia ser 8 generos x 4 rasgos."

mas_popular = huella["popularity"].idxmax()
assert mas_popular == "pop", "El genero mas popular deberia ser pop."
print("Mapa validado. Insignia desbloqueada: cartografo del sonido.")

# %% [markdown]
# <details><summary><b>Salida esperada</b> (ábrelo solo después de predecir)</summary>
#
# ```
# Mapa validado. Insignia desbloqueada: cartografo del sonido.
# ```
#
# </details>

# %% [markdown]
# Si ves ese mensaje, enhorabuena de verdad: tienes tu figura del sonido
# *y* tu mapa, los dos trofeos del encargo, y te has ganado la insignia
# **cartógrafo del sonido**. Has aprendido a convertir tres mil trescientas
# cifras mudas en imágenes que hablan, y —más importante— a hacerlo sin
# engañar a nadie ni dejar a nadie fuera. Eso es un cartógrafo del sonido de
# verdad.

# %% [markdown]
# ## Retos: elige tu nivel
#
# ★ imprescindible · ★★ te reta · ★★★ es de jefe. Y en todos: **predice antes de ejecutar**.
#
# - **★** **Cambia el color del mejor.** En la figura de barras, cambia el bermellón `"#D55E00"` del género más popular por el verde `"#009E73"`. Ejecuta y mira: ¿sigue guiando la vista igual de bien? ¿Qué color grita más «mírame»?
# - **★** **Tu propio punto dulce.** Dibuja la línea de la popularidad según la energía (la del (ver el libro: ssec:m05-lineas)) y, antes de ejecutar, apuesta: ¿a qué nivel de energía estará la cima? Comprueba con `perfil.idxmax()` y con tus ojos en la figura.
# - **★** **El eje tramposo, en tus manos.** Coge la figura de barras y añádele `ax.set_xlim(86, 92)`. Ejecuta. ¿A que ahora el jazz y la clásica parecen no gustarle a nadie y el pop arrasar? Acabas de fabricar una mentira. Bórrala.
# - **★** **Explícitas.** Con un `groupby` sobre la columna `explicit` (falso = limpia, verdadero = explícita), saca la popularidad media de cada grupo y dibújala en dos barras. ¿Gustan más las explícitas?
# - **★★** **Energía y alegría.** Haz un gráfico de dispersión de `energy` (eje X) contra `valence` (eje Y), con una muestra de 1500 filas y `random_state=42`. Calcula la correlación con `musica["valence"].corr(musica["energy"])`. ¿Sube o baja la nube? ¿Tiene sentido que las canciones con más energía suenen más alegres?
# - **★★** **Barras por bailabilidad.** Dibuja seis barras con la bailabilidad media de cada género de tu lista. Ordénalas por valor y resalta la más bailable. ¿Cuál es? (Pista: el reggaeton pega fuerte aquí).
# - **★★** **Dos líneas, doble codificación.** En un mismo `ax`, dibuja la energía media y la alegría media por tramo de `danceability` (redondeada a un decimal). Que una línea sea continua y la otra de puntos (`ls=":"`), además de dos colores Okabe-Ito, y añade una `ax.legend()`. Así se leería aunque se imprimiera en blanco y negro.
# - **★★** **El mapa, con más géneros.** Rehaz el mapa de calor con diez géneros en vez de ocho, y añade una quinta columna: la duración media en minutos (`duration_ms / 60000`) reescalada de 0 a 1. ¿Qué género destaca por ser el más largo?
# - **★★★** **El jefe: calcula tú el factor de mentira.** Con las dos medias casi iguales (87,1 y 87,2) y un eje que empieza en 87,0, calcula a mano cuánto exagera el dibujo. Pista: la parte visible de cada barra es su valor menos 87,0; divide la diferencia *aparente* entre la diferencia *real* (0,1). Compara tu número con el «más de ochocientos» del texto.
# - **★★★** **El jefe: el panel de cuatro.** Junta en una sola figura de cuatro paneles (`plt.subplots(2, 2)`) tus cuatro vistas: barras de popularidad por género, línea de popularidad por energía, barras de energía por género y el mapa de calor. Pon un título a cada panel y un `fig.tight_layout()`. Es el cuadro de mando del sonido, en una imagen.
# - **★★★** **El jefe: pon un titular honrado.** Coge tu figura de la victoria y cámbiale el título por una *frase con conclusión*, no una etiqueta: en vez de «popularidad y energía por género», algo como «el pop manda en gusto, pero el rock es el más eléctrico». Un titular que se pueda creer o discutir. Ese es el paso de un gráfico para descubrir a un gráfico para comunicar.
#
# *Pistas y soluciones de la misión 5: en el apéndice del libro. Entra ahí **después** de intentarlo.*

# %% [markdown]
# *¿Te has atascado?* En el
# apéndice~(ver el libro: ap:sol-m05) tienes, para cada reto, primero una pista y solo
# después la solución. Pero el pacto es este: entra ahí *después* de
# haberlo intentado de verdad.

# %% [markdown]
# [title=Para saber más: exploración frente a comunicación]
# Hay dos clases de gráfico que se parecen en el código y en poco más. El
# *exploratorio* es para ti: rápido, feo, sin pulir, hecho para descubrir
# —veinte figuras amontonadas para ver cuál esconde algo raro—. El de
# *comunicación* es para otros: cuidado, con un solo mensaje en primer plano,
# un titular que enuncia la conclusión, lo importante resaltado y lo demás
# atenuado. Ni publiques un borrador exploratorio ni pierdas horas maquillando algo
# que solo ibas a mirar tú. Las figuras de esta misión, con sus títulos, sus
# colores elegidos y su honradez, son ya de comunicación: están hechas para
# enseñar.

# %% [markdown]
# ## Tu caja de herramientas

# %% [markdown]
# Mira todo lo que sabes dibujar ahora y hace unas páginas no. Pégala en la
# bitácora y vuelve a ella cuando dudes.

# %% [markdown]
# ## Cuando quieras ir en serio
