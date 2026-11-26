from pathlib import Path

import matplotlib.pyplot as plt

from vacunacion import DIAS, N, simular


def main():
    fig, ax = plt.subplots(figsize=(11, 6), layout="constrained") #Hoja donde se dibuja la curva
    grupos = ("Susceptibles", "Infectados", "Recuperados", "Vacunados")
    colores = ("#0072B2", "#D55E00", "#009E73", "#8E56A0")
    colores_leyenda = []

    for estrategia, estilo, preventiva, color_texto in (
        ("Preventiva", "-", True, "#005A9C"),
        ("Reactiva", "--", False, "#A44200"),
    ):
        historial, equilibrio = simular(preventiva)
        for grupo, color, valores in zip(grupos, colores, zip(*historial)):
            ax.plot(range(DIAS + 1), valores, estilo, color=color,
                    label=f"{grupo} · {estrategia}")
            colores_leyenda.append(color_texto)

        if equilibrio is None:
            print(f"{estrategia}: equilibrio no observado hasta el día {DIAS}")
        else:
            print(f"{estrategia}: equilibrio aproximado en la iteración {equilibrio}")
            ax.axvline(equilibrio, color=color_texto, linestyle=":", linewidth=1)
            ax.text(
                equilibrio, 0.98,
                f"{estrategia}\nEquilibrio aprox.\nDía {equilibrio}",
                transform=ax.get_xaxis_transform(), ha="center", va="top",
                color=color_texto, fontsize=7,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 2},
            )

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


if __name__ == "__main__":
    main()
