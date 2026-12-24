"""Draw the README charts from the CSV files in this folder.

Usage: python analysis/plot_results.py   (needs matplotlib)
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FIGURES = HERE.parent / "figures"
LIMIT_C = 85
LABELS = {
    "A": "A  bare FR-4", "B": "B  1 copper layer", "C": "C  2 copper layers",
    "D": "D  4 copper layers", "E": "E  rectangular fins", "F": "F  triangular fins",
    "G": "G  cylindrical pins", "H": "H  conical pins",
    "I": "I  4 layers + pins", "J": "J  1 layer + pins",
}


def read(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clean(ax):
    ax.spines[["top", "right"]].set_visible(False)


def plot_designs():
    rows = read("results.csv")
    temps = [float(r["max_chip_temp_C"]) for r in rows]
    colors = ["#2a78d6" if r["design"] in "IJ" else "#b5b4ac" for r in rows]
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh([LABELS[r["design"]] for r in rows], temps, color=colors)
    ax.bar_label(bars, fmt="%.1f", padding=4,
                 bbox={"fc": "white", "ec": "none", "pad": 1})
    ax.axvline(LIMIT_C, color="#333333", ls="--", lw=1)
    ax.text(LIMIT_C + 2, -0.75, "85 °C limit", va="center")
    ax.set_ylim(len(rows) - 0.4, -1.1)
    ax.set_xlabel("Maximum chip temperature, Fluent (°C)")
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIGURES / "max_chip_temperature.png", dpi=160)


def plot_mesh():
    rows = read("mesh_independence.csv")
    x = [int(r["elements"]) / 1000 for r in rows]
    y = [float(r["max_chip_temp_C"]) for r in rows]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(x, y, "o-", color="#2a78d6")
    for r, a, b in zip(rows, x, y):
        ax.annotate(f"{r['mesh']}\n{b:.1f} °C", (a, b), xytext=(8, 7),
                    textcoords="offset points", ha="left")
    ax.axhline(LIMIT_C, color="#333333", ls="--", lw=1)
    ax.text(200, LIMIT_C + 0.3, "85 °C limit")
    ax.set(xlim=(180, 1180), ylim=(79, 97), xlabel="Elements (thousands)",
           ylabel="Max chip temperature, Design D (°C)")
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIGURES / "mesh_independence.png", dpi=160)


if __name__ == "__main__":
    plot_designs()
    plot_mesh()
