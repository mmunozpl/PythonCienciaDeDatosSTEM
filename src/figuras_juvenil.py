"""Generador reproducible de las figuras del libro juvenil «Ciencia de
Datos para futuros cientificos» (caso: la musica de Spotify).

Produce las 22 figuras que las misiones referencian, como PDF vectorial
en ``latex/figures/``. Usa el estilo Okabe-Ito del propio libro
(``estilo_juvenil``), apto para daltonicos. Donde una mision ENSENA el
codigo de la figura al lector (celdas Colab), este generador reproduce
ese mismo codigo para que la figura COINCIDA con lo impreso.

Semilla global 42 (y las semillas locales que fija cada mision: 2026 en
la M6/M7, 7 en la M9). Ejecutar con el interprete de envPCD:

    /home/manpla/miniconda3/envs/envPCD/bin/python figuras_juvenil.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

# --- estilo del libro (paleta Okabe-Ito, ejes recesivos) --------------
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from estilo_juvenil import (  # noqa: E402
    AZUL,       # #0072B2
    NARANJA,    # #E69F00
    VERDE,      # #009E73
    BERMELLON,  # #D55E00
    GRIS,       # #8a8a8a
    TINTA,      # #1a1a1a
    aplicar,
)

aplicar()

np.random.seed(42)

CSV = AQUI / "musica.csv"
FIG = AQUI / "latex" / "figures"

musica = pd.read_csv(CSV)

# el «punado» de seis generos reconocibles de la Mision 5
GENEROS6 = ["pop", "rock", "classical", "hip-hop", "jazz", "reggaeton"]
hueco = musica[musica["track_genre"].isin(GENEROS6)]

# perfil de popularidad por nivel de energia (M5): once numeros
NIVEL = (musica["energy"] * 10).round() / 10
PERFIL = musica.groupby(NIVEL)["popularity"].mean().round(1)

POP_MEDIA = round(float(musica["popularity"].mean()), 1)  # 67.8


def guardar(fig, nombre, rect=None):
    """Ajusta, guarda como PDF vectorial determinista y cierra."""
    ruta = FIG / f"{nombre}.pdf"
    if rect is not None:
        fig.tight_layout(rect=rect)
    else:
        fig.tight_layout()
    fig.savefig(ruta, metadata={"CreationDate": None})
    plt.close(fig)
    return ruta.stat().st_size


# =====================================================================
# MISION 3  —  el ranking de generos por popularidad
# =====================================================================
def mis03_ranking(nombre):
    """Barras del top-8 de generos por popularidad media (codigo M3)."""
    top = (musica.groupby("track_genre")["popularity"]
           .mean().sort_values(ascending=False).head(8))
    # colores del codigo de la mision: la ganadora en rojo, resto azul
    colores = ["#c0392b" if g == top.index[0] else "#5b8bbf"
               for g in top.index]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(top.index[::-1], top.values[::-1], color=colores[::-1])
    ax.set_xlabel("popularidad media")
    ax.set_title("Los generos con las canciones mas populares")
    for y, v in enumerate(top.values[::-1]):
        ax.text(v + 0.4, y, f"{v:.1f}", va="center", color=TINTA,
                fontsize=9)
    ax.set_xlim(0, top.max() * 1.08)
    return guardar(fig, nombre)


# =====================================================================
# MISION 5  —  ocho figuras del sonido (genero / rasgos)
# =====================================================================
def mis05_tabla_vs_grafico(nombre):
    """Los mismos 11 numeros: tabla (izq) frente a linea (der)."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.6),
                               gridspec_kw={"width_ratios": [1, 1.5]})
    # (izq) la tabla, cifra a cifra
    a.axis("off")
    a.set_title("Tabla: cifra a cifra", fontsize=11)
    filas = [["energia", "popularidad"]]
    for x, y in zip(PERFIL.index, PERFIL.values):
        filas.append([f"{x:.1f}", f"{y:.1f}"])
    tabla = a.table(cellText=filas[1:], colLabels=filas[0],
                    cellLoc="center", loc="center",
                    colColours=["#e6e6e6", "#e6e6e6"])
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(8.5)
    tabla.scale(1.0, 1.12)
    # (der) la misma info como linea: aparece la loma
    b.plot(PERFIL.index, PERFIL.values, color=AZUL, marker="o")
    b.set_xlabel("energia (0 a 1)")
    b.set_ylabel("popularidad media")
    b.set_title("Grafico: de un vistazo")
    cima = PERFIL.idxmax()
    b.annotate("punto dulce", xy=(cima, PERFIL.max()),
               xytext=(cima - 0.42, PERFIL.max() - 6), color=TINTA,
               fontsize=9, arrowprops={"arrowstyle": "->",
                                       "color": TINTA, "lw": 1})
    return guardar(fig, nombre)


def mis05_barras(nombre):
    """Popularidad media de 6 generos: ordenadas, mejor resaltado (M5)."""
    med = hueco.groupby("track_genre")["popularity"].mean().round(1)
    med = med.sort_values()
    colores = ["#8a8a8a"] * len(med)
    colores[-1] = "#D55E00"
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.barh(range(len(med)), med.values, color=colores)
    ax.set_yticks(range(len(med)))
    ax.set_yticklabels(med.index)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.6, len(med) + 0.1)
    ax.axvline(POP_MEDIA, color="#1a1a1a", ls=":")
    ax.text(POP_MEDIA, len(med) - 0.5, f"media {POP_MEDIA}", color=TINTA,
            fontsize=8, ha="center", va="bottom")
    ax.set_xlabel("popularidad media (0-100)")
    for y, v in enumerate(med.values):
        ax.text(v + 1, y, f"{v:.1f}", va="center", color=TINTA,
                fontsize=9)
    ax.set_title("El pop lidera la popularidad media")
    return guardar(fig, nombre)


def mis05_liefactor(nombre):
    """El eje truncado como factor de mentira: dos paneles (M5)."""
    med = hueco.groupby("track_genre")["popularity"].mean().round(1)
    dos = med.loc[["hip-hop", "rock"]]
    fig, (mal, bien) = plt.subplots(1, 2, figsize=(6.4, 3.2))
    mal.bar(dos.index, dos.values, color=["#8a8a8a", "#D55E00"])
    mal.set_ylim(87.0, 87.3)
    mal.set_title("Eje tramposo")
    mal.set_ylabel("popularidad media")
    bien.bar(dos.index, dos.values, color=["#8a8a8a", "#D55E00"])
    bien.set_ylim(0, 100)
    bien.set_title("Eje honrado")
    bien.set_ylabel("popularidad media")
    return guardar(fig, nombre)


def mis05_dispersion(nombre):
    """Dispersion bailabilidad-alegria, muestra de 1500 (M5)."""
    muestra = musica.sample(1500, random_state=42)
    r = musica["valence"].corr(musica["danceability"])
    fig, ax = plt.subplots(figsize=(5.4, 3.5))
    ax.scatter(muestra["danceability"], muestra["valence"],
               color="#0072B2", alpha=0.25)
    ax.set_xlabel("bailabilidad (0 a 1)")
    ax.set_ylabel("alegria (0 a 1)")
    ax.set_title("Cuanto mas bailable, mas alegre")
    ax.annotate(f"r = {r:.2f}", xy=(0.04, 0.92),
                xycoords="axes fraction", color=TINTA, fontsize=10)
    return guardar(fig, nombre)


def mis05_histograma(nombre):
    """Histograma de la popularidad, con umbral en 80 (M5)."""
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.hist(musica["popularity"], bins=30, color="#0072B2",
            edgecolor="white")
    ax.axvline(80, color="#1a1a1a", ls=":")
    ax.text(80.5, ax.get_ylim()[1] * 0.9, "80", color=TINTA,
            fontsize=8)
    ax.set_xlabel("popularidad (0-100)")
    ax.set_ylabel("n de canciones")
    ax.set_title("Como se reparten las canciones")
    return guardar(fig, nombre)


def mis05_victoria(nombre):
    """Dos caras de los generos: popularidad (izq) y energia (der) (M5)."""
    porpop = hueco.groupby("track_genre")["popularity"].mean().sort_values()
    porene = hueco.groupby("track_genre")["energy"].mean().sort_values()
    fig, (izq, der) = plt.subplots(1, 2, figsize=(7.6, 3.1))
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
    return guardar(fig, nombre)


def mis05_comparacion(nombre):
    """Dos rasgos contra la energia: bailabilidad y alegria (M5)."""
    baile = musica.groupby(NIVEL)["danceability"].mean()
    alegria = musica.groupby(NIVEL)["valence"].mean()
    fig, ax = plt.subplots(figsize=(6.2, 3.5))
    ax.plot(baile.index, baile.values, color="#0072B2",
            marker="o", ls="-", label="bailabilidad")
    ax.plot(alegria.index, alegria.values, color="#D55E00",
            marker="s", ls="--", label="alegria")
    ax.set_xlabel("energia (0 a 1)")
    ax.set_ylabel("valor medio (0 a 1)")
    ax.legend()
    ax.set_title("Bailabilidad y alegria segun la energia")
    return guardar(fig, nombre)


def mis05_mapa(nombre):
    """El mapa del sonido: 8 generos x 4 rasgos (heatmap viridis) (M5)."""
    rasgos = ["popularity", "danceability", "energy", "valence"]
    generos8 = ["classical", "ambient", "jazz", "pop",
                "hip-hop", "reggaeton", "rock", "metal"]
    huella = musica[musica["track_genre"].isin(generos8)]
    huella = huella.groupby("track_genre")[rasgos].mean()
    huella = huella.reindex(generos8)
    huella["popularity"] = huella["popularity"] / 100
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    im = ax.imshow(huella.values, aspect="auto", cmap="viridis")
    ax.set_yticks(range(len(generos8)))
    ax.set_yticklabels(generos8)
    ax.set_xticks(range(len(rasgos)))
    ax.set_xticklabels(["popularidad", "baile", "energia", "alegria"])
    fig.colorbar(im, ax=ax, label="valor (0 a 1)")
    ax.set_title("El mapa del sonido de los generos")
    ax.grid(False)
    return guardar(fig, nombre)


# =====================================================================
# MISION 6  —  medir sin enganarte (danceability del reggaeton)
# =====================================================================
def mis06_hist(nombre):
    """Dos montanas de danceability: reggaeton vs resto, en proporcion."""
    reggaeton = musica[musica["track_genre"] == "reggaeton"]["danceability"]
    resto = musica[musica["track_genre"] != "reggaeton"]["danceability"]
    bins = np.arange(0, 1.02, 0.05)
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    ax.hist(resto, bins=bins, density=True, color=NARANJA, alpha=0.65,
            label="resto (3321)")
    ax.hist(reggaeton, bins=bins, density=True, color=AZUL, alpha=0.7,
            label="reggaeton (30)")
    ax.axvline(resto.mean(), color=NARANJA, ls="--", lw=1.6)
    ax.axvline(reggaeton.mean(), color=AZUL, ls="--", lw=1.6)
    ax.annotate(f"media {resto.mean():.2f}", xy=(resto.mean(), 0),
                xytext=(resto.mean() - 0.30, ax.get_ylim()[1] * 0.86),
                color=TINTA, fontsize=8.5)
    ax.annotate(f"media {reggaeton.mean():.2f}",
                xy=(reggaeton.mean(), 0),
                xytext=(reggaeton.mean() - 0.02,
                        ax.get_ylim()[1] * 0.96),
                color=TINTA, fontsize=8.5)
    ax.set_xlabel("bailabilidad (0 a 1)")
    ax.set_ylabel("proporcion de canciones")
    ax.legend()
    ax.set_title("Reggaeton frente al resto del catalogo")
    return guardar(fig, nombre)


def mis06_azar(nombre):
    """10000 diferencias fabricadas por puro azar (permutacion) (M6)."""
    rng = np.random.default_rng(2026)
    pot = rng.normal(0.58, 0.17, 60).round(2)
    difs = []
    for _ in range(10000):
        rng.shuffle(pot)
        difs.append(pot[:30].mean() - pot[30:].mean())
    difs = np.array(difs)
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.hist(difs, bins=41, color="#c9c9c9", edgecolor="white")
    ytop = ax.get_ylim()[1]
    # reggaeton vs reggae: +0,01, cae DENTRO de la campana (naranja)
    ax.axvline(0.01, color=NARANJA, lw=2)
    ax.annotate("reggaeton vs reggae\n+0,01 (dentro)",
                xy=(0.01, ytop * 0.55),
                xytext=(0.055, ytop * 0.7), color=TINTA, fontsize=8.5,
                arrowprops={"arrowstyle": "->", "color": NARANJA,
                            "lw": 1.2})
    # reggaeton vs resto: +0,19, se escapa del grafico (bermellon)
    ax.annotate("reggaeton vs resto\n+0,19 (fuera de la campana)",
                xy=(0.185, ytop * 0.04),
                xytext=(0.07, ytop * 0.34), color=TINTA, fontsize=8.5,
                arrowprops={"arrowstyle": "->", "color": BERMELLON,
                            "lw": 1.6})
    ax.set_xlim(-0.2, 0.21)
    ax.set_xlabel("diferencia de medias inventada por el azar")
    ax.set_ylabel("n de repartos (de 10000)")
    ax.set_title("La campana del azar: 10000 diferencias sin nada real")
    return guardar(fig, nombre)


def mis06_margen(nombre):
    """Medias con su margen del 95%: quien se distingue y quien no (M6)."""
    def media_margen(s):
        m = float(s.mean())
        err = 1.96 * float(s.std()) / np.sqrt(len(s))
        return m, err

    regg = musica[musica["track_genre"] == "reggaeton"]["danceability"]
    resto = musica[musica["track_genre"] != "reggaeton"]["danceability"]
    reggae = musica[musica["track_genre"] == "reggae"]["danceability"]

    filas = [
        ("reggaeton", regg, AZUL, 3),
        ("resto", resto, NARANJA, 2),
        ("reggaeton", regg, GRIS, 1),
        ("reggae", reggae, GRIS, 0),
    ]
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    for etiqueta, serie, color, y in filas:
        m, err = media_margen(serie)
        ax.errorbar(m, y, xerr=err, fmt="o", color=color, ms=9,
                    capsize=5, elinewidth=2.2)
        ax.text(m, y + 0.16, f"{m:.2f} +- {err:.2f}", ha="center",
                color=TINTA, fontsize=8.5)
    ax.set_yticks([3, 2, 1, 0])
    ax.set_yticklabels(["reggaeton", "resto", "reggaeton", "reggae"])
    ax.axhline(1.5, color="#dddddd", lw=1)
    ax.text(0.895, 2.5, "se distinguen\n(de fiar)", color=TINTA,
            fontsize=8.5, ha="center", va="center")
    ax.text(0.895, 0.5, "se pisan\n(no se decide)", color=TINTA,
            fontsize=8.5, ha="center", va="center")
    ax.set_xlim(0.5, 0.98)
    ax.set_ylim(-0.5, 3.6)
    ax.set_xlabel("bailabilidad media (con margen del 95%)")
    ax.set_title("El margen decide cuando una diferencia cuenta")
    ax.grid(True, axis="x")
    return guardar(fig, nombre)


# =====================================================================
# MISION 7  —  adivina el genero por el sonido (clasificacion)
# Las cifras son las IMPRESAS en la mision (verificadas y fijas), para
# que cada figura coincida con el Verbatim que ve el lector.
# =====================================================================
GEN5 = ["classical", "heavy-metal", "hip-hop", "jazz", "reggaeton"]

# matriz de confusion del bosque en el examen (M7, labels ordenadas)
CONF = np.array([[5, 0, 0, 1, 0],
                 [0, 5, 0, 1, 0],
                 [0, 1, 1, 0, 4],
                 [0, 1, 1, 3, 1],
                 [0, 0, 2, 0, 4]])


def mis07_sobreajuste(nombre):
    """La brecha del sobreajuste: estudio vs examen segun profundidad."""
    prof = [1, 2, 3, 5, 10, 12]     # 12 = «sin limite» (None)
    etiq = ["1", "2", "3", "5", "10", "sin\nlimite"]
    estudio = [39.0, 59.3, 73.7, 85.6, 100.0, 100.0]
    examen = [40.0, 56.7, 50.0, 46.7, 50.0, 50.0]
    x = range(len(prof))
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.plot(x, estudio, color=AZUL, marker="o", label="estudio (train)")
    ax.plot(x, examen, color=BERMELLON, marker="s",
            label="examen (test)")
    imejor = int(np.argmax(examen))
    ax.annotate("punto dulce", xy=(imejor, examen[imejor]),
                xytext=(imejor + 0.6, examen[imejor] + 14),
                color=TINTA, fontsize=9,
                arrowprops={"arrowstyle": "->", "color": TINTA,
                            "lw": 1})
    ax.set_xticks(list(x))
    ax.set_xticklabels(etiq)
    ax.set_xlabel("profundidad del arbol (mas a la derecha, mas listo)")
    ax.set_ylabel("aciertos (%)")
    ax.set_ylim(0, 108)
    ax.legend()
    ax.set_title("La brecha del sobreajuste")
    return guardar(fig, nombre)


def mis07_comparacion(nombre):
    """Tres modelos, un examen: regla boba, arbol, bosque (M7)."""
    labels = ["regla boba", "arbol", "bosque"]
    acc = [20.0, 50.0, 60.0]
    colores = [GRIS, AZUL, "#D55E00"]
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    ax.bar(labels, acc, color=colores, width=0.62)
    ax.set_ylim(0, 70)
    ax.set_ylabel("aciertos en el examen (%)")
    for i, v in enumerate(acc):
        ax.text(i, v + 1.2, f"{v:.0f}%", ha="center", color=TINTA,
                fontsize=10)
    ax.set_title("Tres modelos, un examen")
    return guardar(fig, nombre)


def mis07_real_vs_pred(nombre):
    """Matriz de confusion del bosque, como mapa de calor (M7)."""
    fig, ax = plt.subplots(figsize=(5.6, 4.6))
    im = ax.imshow(CONF, cmap="Blues")
    ax.set_xticks(range(len(GEN5)))
    ax.set_yticks(range(len(GEN5)))
    ax.set_xticklabels(GEN5, rotation=40, ha="right", fontsize=8.5)
    ax.set_yticklabels(GEN5, fontsize=8.5)
    ax.set_xlabel("genero predicho")
    ax.set_ylabel("genero real")
    vmax = CONF.max()
    for i in range(len(GEN5)):
        for j in range(len(GEN5)):
            col = "white" if CONF[i, j] > vmax * 0.55 else TINTA
            ax.text(j, i, str(CONF[i, j]), ha="center", va="center",
                    color=col, fontsize=10)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04,
                 label="n de canciones")
    ax.set_title("Lo real frente a lo predicho")
    ax.grid(False)
    return guardar(fig, nombre)


def mis07_dia(nombre):
    """Acierto genero a genero (diagonal / fila de la matriz) (M7).

    Reconducido: la figura temporal del aire se sustituye por el acierto
    desglosado por genero, coherente con la clasificacion musical.
    """
    aciertos = np.diag(CONF)
    totales = CONF.sum(axis=1)
    pct = np.round(aciertos / totales * 100).astype(int)
    orden = np.argsort(pct)          # de menos a mas acierto
    labels = [GEN5[i] for i in orden]
    valores = pct[orden]
    colores = [GRIS] * len(valores)
    colores[-1] = "#009E73"
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.barh(range(len(valores)), valores, color=colores)
    ax.set_yticks(range(len(valores)))
    ax.set_yticklabels(labels)
    ax.set_xlim(0, 100)
    ax.axvline(60, color=TINTA, ls=":")
    ax.text(60 + 1.5, 0.1, "media 60%", color=TINTA, fontsize=8)
    for y, v in enumerate(valores):
        ax.text(v + 1.5, y, f"{v}%", va="center", color=TINTA,
                fontsize=9)
    ax.set_xlabel("aciertos en el examen (%)")
    ax.set_title("El acierto, genero a genero")
    return guardar(fig, nombre)


# =====================================================================
# MISION 8  —  protege tu huella (reidentificacion pista a pista)
# Valores sinteticos (600 perfiles de escucha, semilla 42), tal cual la
# mision los imprime y su recuadro de codigo los dibuja.
# =====================================================================
def mis08_pistas(nombre):
    """El embudo de reidentificacion y el % de perfiles senalados (M8)."""
    pasos = ["grupo", "+genero", "+franja", "+artista", "+tema"]
    quedan = [600, 109, 36, 5, 1]
    etiquetas = ["1", "2", "3", "4"]
    senialados = [0.0, 0.0, 13.2, 94.3]
    fig, (izq, der) = plt.subplots(1, 2, figsize=(9, 3.6))
    izq.plot(pasos, quedan, marker="o", color=AZUL)
    izq.set_yscale("log")
    izq.set_title("(a) el embudo de Alex")
    izq.set_ylabel("personas que aun encajan")
    izq.tick_params(axis="x", labelrotation=20)
    for x, y in zip(pasos, quedan):
        izq.annotate(str(y), (x, y), xytext=(0, 6),
                     textcoords="offset points", ha="center",
                     color=TINTA, fontsize=9)
    der.bar(etiquetas, senialados, color=BERMELLON)
    der.set_title("(b) porcentaje senialado")
    der.set_xlabel("numero de pistas")
    der.set_ylabel("% de personas unicas")
    der.set_ylim(0, 105)
    for x, y in zip(etiquetas, senialados):
        der.annotate(f"{y}%", (x, y), xytext=(0, 4),
                     textcoords="offset points", ha="center",
                     color=TINTA, fontsize=9)
    return guardar(fig, nombre)


# =====================================================================
# MISION 9  —  el jefe final (biblioteca de escucha personal)
# Reproduce la biblioteca sintetica de la mision (semilla 42) y sus
# cinco figuras con el codigo savefig inline del capitulo.
# =====================================================================
def _biblioteca():
    """Fabrica 'limpio' (97 canciones) igual que la Mision 9."""
    catalogo = pd.read_csv(CSV)
    rng = np.random.default_rng(42)
    receta = {"reggaeton": 30, "pop": 25, "rock": 20,
              "salsa": 15, "classical": 10}
    trozos = []
    for genero, cuantas in receta.items():
        del_genero = catalogo[catalogo["track_genre"] == genero]
        trozos.append(del_genero.sample(n=cuantas, random_state=rng))
    mi_musica = pd.concat(trozos, ignore_index=True)
    mi_musica.loc[40, "duration_ms"] = 0
    mi_musica.loc[80, "tempo"] = 0
    mi_musica.loc[95, "energy"] = np.nan
    mi_musica.loc[mi_musica["duration_ms"] <= 0, "duration_ms"] = np.nan
    mi_musica.loc[mi_musica["tempo"] <= 0, "tempo"] = np.nan
    return mi_musica.dropna().copy(), catalogo


LIMPIO, CATALOGO = _biblioteca()


def mis09_dispersion(nombre):
    """La nube de tu gusto: energia vs bailabilidad (M9)."""
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.scatter(LIMPIO["energy"], LIMPIO["danceability"],
               color="#0072B2", alpha=0.6)
    ax.set_xlabel("energia")
    ax.set_ylabel("bailabilidad")
    ax.set_title("La nube de tu gusto")
    return guardar(fig, nombre)


def mis09_mapacalor(nombre):
    """Mapa de calor de tu gusto: genero x rasgo (magma) (M9)."""
    rasgos3 = ["danceability", "energy", "valence"]
    tabla = LIMPIO.groupby("track_genre")[rasgos3].mean()
    tabla = tabla.sort_values("danceability", ascending=False)
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    mapa = ax.imshow(tabla.values, cmap="magma", vmin=0, vmax=1,
                     aspect="auto")
    ax.set_xticks(range(3))
    ax.set_xticklabels(["bailable", "energia", "alegria"])
    ax.set_yticks(range(len(tabla)))
    ax.set_yticklabels(tabla.index)
    fig.colorbar(mapa, ax=ax, label="valor medio (0 a 1)")
    ax.set_title("El mapa de calor de tu gusto")
    ax.grid(False)
    return guardar(fig, nombre)


def mis09_generos(nombre):
    """Cuantas canciones muy bailables (>0.7) por genero (M9)."""
    muy = LIMPIO["danceability"] > 0.7
    por_genero = LIMPIO.assign(muy=muy).groupby("track_genre")["muy"].sum()
    por_genero = por_genero.sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.bar(por_genero.index, por_genero.values, color="#D55E00")
    ax.set_xlabel("genero")
    ax.set_ylabel("canciones muy bailables (> 0.7)")
    for i, v in enumerate(por_genero.values):
        ax.text(i, v + 0.3, str(int(v)), ha="center", color=TINTA,
                fontsize=9)
    ax.set_title("Canciones de fiesta por genero")
    return guardar(fig, nombre)


def mis09_comparacion(nombre):
    """Dos generos, dos montanas: classical vs reggaeton (M9)."""
    regg = LIMPIO[LIMPIO["track_genre"] == "reggaeton"]["danceability"]
    clas = LIMPIO[LIMPIO["track_genre"] == "classical"]["danceability"]
    bins = np.arange(0, 1.05, 0.1)
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.hist(clas, bins=bins, color="#0072B2", alpha=0.7,
            label="classical")
    ax.hist(regg, bins=bins, color="#D55E00", alpha=0.7,
            label="reggaeton")
    ax.set_xlabel("bailabilidad")
    ax.set_ylabel("numero de canciones")
    ax.legend()
    ax.set_title("Dos generos, dos montanas")
    return guardar(fig, nombre)


def mis09_prediccion(nombre):
    """La tendencia hecha recta: bailabilidad -> alegria (M9)."""
    pend, corte = np.polyfit(LIMPIO["danceability"],
                             LIMPIO["valence"], 1)
    recta_x = np.array([LIMPIO["danceability"].min(),
                        LIMPIO["danceability"].max()])
    recta_y = pend * recta_x + corte
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.scatter(LIMPIO["danceability"], LIMPIO["valence"],
               color="#0072B2", alpha=0.6)
    ax.plot(recta_x, recta_y, color="#D55E00", linewidth=2,
            label="recta de tendencia")
    ax.set_xlabel("bailabilidad")
    ax.set_ylabel("alegria (valence)")
    ax.legend()
    ax.set_title("La tendencia, hecha recta")
    return guardar(fig, nombre)


FIGURAS = [
    ("mis03_ranking", mis03_ranking),
    ("mis05_tabla_vs_grafico", mis05_tabla_vs_grafico),
    ("mis05_barras", mis05_barras),
    ("mis05_liefactor", mis05_liefactor),
    ("mis05_dispersion", mis05_dispersion),
    ("mis05_histograma", mis05_histograma),
    ("mis05_victoria", mis05_victoria),
    ("mis05_comparacion", mis05_comparacion),
    ("mis05_mapa", mis05_mapa),
    ("mis06_hist", mis06_hist),
    ("mis06_azar", mis06_azar),
    ("mis06_margen", mis06_margen),
    ("mis07_sobreajuste", mis07_sobreajuste),
    ("mis07_comparacion", mis07_comparacion),
    ("mis07_real_vs_pred", mis07_real_vs_pred),
    ("mis07_dia", mis07_dia),
    ("mis08_pistas", mis08_pistas),
    ("mis09_dispersion", mis09_dispersion),
    ("mis09_mapacalor", mis09_mapacalor),
    ("mis09_generos", mis09_generos),
    ("mis09_comparacion", mis09_comparacion),
    ("mis09_prediccion", mis09_prediccion),
]


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    print(f"biblioteca M9: {len(LIMPIO)} canciones; reggaeton mean "
          f"{LIMPIO[LIMPIO['track_genre']=='reggaeton']['danceability'].mean():.2f}"
          f"  classical n "
          f"{(LIMPIO['track_genre']=='classical').sum()}")
    for nombre, func in FIGURAS:
        size = func(nombre)
        print(f"generada: {nombre} ({size} bytes)")


if __name__ == "__main__":
    main()
