from argparse import ArgumentParser
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

from vacunacion import DIAS, N, simular


def guardar_animacion(fig, ax, curvas, marcas, ruta):
    contador = ax.text(0.02, 0.96, "", transform=ax.transAxes, va="top")

    def actualizar(dia):
        for linea, valores in curvas:
            linea.set_data(range(dia + 1), valores[:dia + 1])
        for equilibrio, linea, etiqueta in marcas:
            linea.set_visible(dia >= equilibrio)
            etiqueta.set_visible(dia >= equilibrio)
        contador.set_text(f"Día {dia} de {DIAS}")

    dias = set(range(0, DIAS + 1, 2)) | {DIAS}
    dias.update(equilibrio for equilibrio, _, _ in marcas)
    animacion = FuncAnimation(fig, actualizar, frames=sorted(dias))
    animacion.save(ruta, writer=PillowWriter(fps=16), dpi=70)


def main(animar=False):
    fig, ax = plt.subplots(figsize=(11, 6), layout="constrained")
    dias = range(DIAS + 1)
    grupos = (
        ("Susceptibles", "#0072B2"),
        ("Infectados", "#D55E00"),
        ("Recuperados", "#009E73"),
        ("Vacunados", "#8E56A0"),
    )
    estrategias = (
        ("Preventiva", "-", True, "#005A9C"),
        ("Reactiva", "--", False, "#A44200"),
    )
    colores_leyenda = []
    curvas = []
    marcas = []

    for estrategia, estilo, preventiva, color_texto in estrategias:
        historial, equilibrio = simular(preventiva)
        for indice, (grupo, color) in enumerate(grupos):
            # La misma posición de cada estado contiene los datos de este grupo.
            valores = [estado[indice] for estado in historial]
            linea = ax.plot(
                dias, valores, estilo, color=color, label=f"{grupo} · {estrategia}"
            )[0]
            curvas.append((linea, valores))
            colores_leyenda.append(color_texto)

        if equilibrio is None:
            print(f"{estrategia}: equilibrio no observado hasta el día {DIAS}")
            continue

        print(f"{estrategia}: equilibrio aproximado en la iteración {equilibrio}")
        marca = ax.axvline(equilibrio, color=color_texto, linestyle=":", linewidth=1)
        etiqueta = ax.text(
            equilibrio, 0.98,
            f"{estrategia}\nEquilibrio aprox.\nDía {equilibrio}",
            transform=ax.get_xaxis_transform(), ha="center", va="top",
            color=color_texto, fontsize=7,
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 2},
        )
        marcas.append((equilibrio, marca, etiqueta))

    ax.set(title="Modelo SIRV (RK4) · Vacunación preventiva y reactiva",
           xlabel="Día (una iteración por día)", ylabel="Personas",
           xlim=(0, DIAS), ylim=(0, N))
    ax.grid(axis="y", alpha=0.25)
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5), frameon=False,
              labelcolor=colores_leyenda)
    carpeta = Path(__file__).resolve().parent / "resultados"
    carpeta.mkdir(exist_ok=True)
    ruta = carpeta / "simulacion_sirv.png"
    fig.savefig(ruta, dpi=160)
    print(f"Gráfica guardada en {ruta}")
    if animar:
        ruta_gif = carpeta / "simulacion_sirv.gif"
        guardar_animacion(fig, ax, curvas, marcas, ruta_gif)
        print(f"Animación guardada en {ruta_gif}")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--animar", action="store_true", help="Genera también un GIF.")
    main(animar=parser.parse_args().animar)
