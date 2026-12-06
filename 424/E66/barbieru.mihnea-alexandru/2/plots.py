import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from config import EXPORTS
from .analysis import TITLES, load_data, make_figure


def main():
    frame = load_data()
    EXPORTS.mkdir(exist_ok=True)
    root = tk.Tk()
    root.title("Problema 2 · E66")
    tabs = ttk.Notebook(root)
    tabs.pack(fill="both", expand=True)
    for key, title in TITLES.items():
        fig = make_figure(frame, key)
        fig.savefig(EXPORTS / f"{key}.png", dpi=150)
        page = ttk.Frame(tabs)
        tabs.add(page, text=title)
        canvas = FigureCanvasTkAgg(fig, master=page)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
