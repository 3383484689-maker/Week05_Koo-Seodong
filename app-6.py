
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random
import pandas as pd
import math
from matplotlib.colors import hsv_to_rgb

# ====== Step 1: Sakura blob (petal) shape ======
def sakura_blob(center=(0.5, 0.5), r=0.3, points=200, wobble=0.15):
    angles = np.linspace(0, 2*math.pi, points, endpoint=False)
    radii = r * (1 + wobble * (np.random.rand(points)-0.5)) * (0.8 + 0.2*np.cos(angles))
    x = center[0] + radii * np.cos(angles) * 1.2
    y = center[1] + radii * np.sin(angles) * 0.8
    return x, y

# ====== Step 2: Load and manage palette ======
PALETTE_FILE = "sakura_palette.csv"

def read_palette():
    return pd.read_csv(PALETTE_FILE)

def load_sakura_palette():
    df = read_palette()
    return [(row.r, row.g, row.b) for row in df.itertuples()]

# ====== Step 3: Make Sakura palette generator ======
def make_sakura_palette(k=6, mode="pastel", base_h=0.95):
    if mode == "csv":
        return load_sakura_palette()
    cols = []
    for _ in range(k):
        if mode == "pastel":
            h = random.uniform(0.9,0.98)
            s = random.uniform(0.2,0.4)
            v = random.uniform(0.9,1.0)
        elif mode == "vivid":
            h = random.random()
            s = random.uniform(0.8,1.0)
            v = random.uniform(0.8,1.0)
        elif mode == "mono":
            h = base_h
            s = random.uniform(0.2,0.6)
            v = random.uniform(0.5,1.0)
        else:
            h = random.random()
            s = random.uniform(0.3,1.0)
            v = random.uniform(0.5,1.0)
        cols.append(tuple(hsv_to_rgb([h,s,v])))
    return cols

# ====== Step 4: Draw Sakura Poster ======
def draw_sakura_poster_interactive(n_layers=20, wobble=0.15, seed=42):
    random.seed(seed)
    np.random.seed(seed)

    fig, ax = plt.subplots(figsize=(6, 8))
    ax.axis('off')
    ax.set_facecolor((0.97, 0.97, 0.97))

    # Combine pastel + CSV palette
    palette = make_sakura_palette(k=6, mode="pastel") + load_sakura_palette()

    for _ in range(n_layers):
        cx, cy = random.random(), random.random()
        rr = random.uniform(0.08, 0.25)

        x, y = sakura_blob(center=(cx, cy), r=rr, points=200, wobble=wobble)

        angle = random.uniform(0, 2*np.pi)
        x_rot = cx + (x - cx)*np.cos(angle) - (y - cy)*np.sin(angle)
        y_rot = cy + (x - cx)*np.sin(angle) + (y - cy)*np.cos(angle)

        color = random.choice(palette)
        alpha = random.uniform(0.4, 0.7)
        ax.fill(x_rot, y_rot, color=color, alpha=alpha, edgecolor=(0,0,0,0))

    ax.text(0.05, 0.95, "Sakura Poster • Pastel + CSV Colors",
            transform=ax.transAxes, fontsize=12, weight="bold", color="#d94f8b")

    st.pyplot(fig)

# ====== Streamlit UI ======
st.set_page_config(page_title="Sakura Poster", page_icon="🌸", layout="centered")
st.title("🌸 Sakura Poster Generator")
st.markdown("Generative Sakura art using pastel + CSV pink palettes")

n_layers = st.sidebar.slider("Number of Layers", 5, 40, 20)
wobble = st.sidebar.slider("Wobble", 0.01, 0.5, 0.15, 0.01)
seed = st.sidebar.number_input("Random Seed", 0, 9999, 42)
generate = st.sidebar.button("Generate Poster")

if generate:
    draw_sakura_poster_interactive(n_layers=n_layers, wobble=wobble, seed=seed)
else:
    st.info("👈 Adjust settings and click 'Generate Poster' to view your Sakura art.")
