import pandas as pd
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator

from config import CSV_PATH, X, Y

COLUMNS = ["Durata", "Puls", "MaxPuls", "Calorii"]
TITLES = {"toate": "Toate înregistrările", "primele": f"Primele {X} înregistrări",
          "ultimele": f"Ultimele {Y} înregistrări"}


def load_data(path=CSV_PATH):
    frame = pd.read_csv(path, encoding="utf-8")

    if list(frame.columns) != COLUMNS:
        raise ValueError("Coloanele CSV sunt incorecte.")

    if len(frame) < max(X, Y):
        raise ValueError("Numar insuficient de inregistrari.")

    frame = frame.apply(pd.to_numeric, errors="raise")
    frame.index = pd.RangeIndex(1, len(frame) + 1, name="Înregistrare")
    return frame


def select_data(frame, key):
    if key == "toate":
        return frame[COLUMNS]
    if key == "primele":
        return frame.head(X)[["Durata", "Puls", "Calorii"]]
    if key == "ultimele":
        return frame.tail(Y)[["Durata", "Puls"]]
    raise ValueError(f"Selecție necunoscută: {key}")


def quality(frame):
    missing = frame.index[frame.isna().any(axis=1)].tolist()
    inverted = frame.index[frame["Puls"] > frame["MaxPuls"]].tolist()
    return missing, inverted


def make_figure(frame, key):
    data = select_data(frame, key)
    fig = Figure(figsize=(9, 3.9), layout="constrained", facecolor="#ffffff")
    ax = fig.subplots()
    palette = {"Durata": "#ae5b18", "Puls": "#1b58aa", "MaxPuls": "#80529c", "Calorii": "#137f71"}
    if key == "ultimele":
        palette.update(Durata="orange", Puls="blue")
    for column in data:
        ax.plot(data.index, data[column], label=column, color=palette[column],
                marker="." if key == "ultimele" else None, linewidth=1.6)
    ax.set(title=TITLES[key], xlabel="Numărul înregistrării din CSV",
           ylabel="Valoare (min / bătăi pe minut / kcal)" if "Calorii" in data
           else "Valoare (min / bătăi pe minut)")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(axis="y", alpha=0.2)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(ncols=2, fontsize=9)
    return fig
