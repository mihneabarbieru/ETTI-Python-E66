import tkinter as tk
from importlib import import_module
from tkinter import messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

analysis = import_module("2.analysis")


def build_window(root, frame):
    root.title("E66 · Analiza sesiunilor")
    root.geometry("1000x660")
    root.minsize(620, 420)
    header = tk.Frame(root, bg="#172630", padx=22, pady=14)
    header.pack(fill="x")
    tk.Label(header, text="Analiza sesiunilor", bg="#172630", fg="white",
             font=("TkDefaultFont", 20, "bold")).pack(anchor="w")
    tk.Label(header, text=f"E66   /   Grupa 424   ·   {len(frame)} înregistrări",
             bg="#172630", fg="#93e1cc").pack(anchor="w")
    tabs = ttk.Notebook(root)
    tabs.pack(fill="both", expand=True, padx=12, pady=12)
    for key, title in analysis.TITLES.items():
        page = ttk.Frame(tabs)
        tabs.add(page, text=title)
        canvas = FigureCanvasTkAgg(analysis.make_figure(frame, key), master=page)
        toolbar = NavigationToolbar2Tk(canvas, page)
        toolbar.update()
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    page = ttk.Frame(tabs)
    tabs.add(page, text="Date CSV")
    columns = ["Nr.", *frame.columns]
    table = ttk.Treeview(page, columns=columns, show="headings")
    scroll = ttk.Scrollbar(page, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scroll.set)
    scroll.pack(side="right", fill="y")
    table.pack(fill="both", expand=True)
    for col in columns:
        table.heading(col, text=col)
        table.column(col, width=92, anchor="center")
    display = frame.astype(object).where(frame.notna(), "—")
    for record in display.itertuples(name=None):
        table.insert("", "end", values=record)
    return tabs


def main():
    root = tk.Tk()
    try:
        build_window(root, analysis.load_data())
    except (OSError, ValueError) as error:
        messagebox.showerror("Date indisponibile", str(error), parent=root)
        root.destroy()
        return
    root.mainloop()


if __name__ == "__main__":
    main()
