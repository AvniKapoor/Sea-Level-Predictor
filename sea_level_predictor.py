import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

def draw_plot():
    df = pd.read_csv("epa-sea-level.csv")

    fig, ax = plt.subplots(figsize=(16, 9))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit
    x = np.array(df["Year"], dtype=float)
    y = np.array(df["CSIRO Adjusted Sea Level"], dtype=float)
    res1 = linregress(x, y)

    years1 = np.arange(1880, 2051)
    y1 = res1.slope * years1 + res1.intercept
    ax.plot(years1, y1, 'r')

    # Second line of best fit
    df_2000 = df[df["Year"] >= 2000]
    x2 = np.array(df_2000["Year"], dtype=float)
    y2 = np.array(df_2000["CSIRO Adjusted Sea Level"], dtype=float)
    res2 = linregress(x2, y2)

    years2 = np.arange(2000, 2051)
    y2_fit = res2.slope * years2 + res2.intercept
    ax.plot(years2, y2_fit, 'g')

    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")

    plt.savefig("sea_level_plot.png")
    return ax