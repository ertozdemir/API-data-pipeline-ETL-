import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
import os

os.makedirs("plots", exist_ok=True)

def analyses_graphics():
    engine = create_engine("sqlite:///database/usatrade.db")
    query = "SELECT * FROM trade ORDER BY date ASC"
    df = pd.read_sql(query, engine)

    df["date"] = pd.to_datetime(df["date"]).dt.normalize()
    df["open_close"] = df["open"]-df["close"]
    # İlk grafik günler ve open-close değerleri arasındaki değişimi gösteren bir line chart olsun.
    df["high_low"] = df["high"]-df["low"]

    plt.figure(figsize = (12,6))
    plt.subplot(1,2,1)
    sns.lineplot(x="date", y="open_close", data=df)
    plt.gca().xaxis.set_major_locator(plt.MaxNLocator(10))
    plt.xticks(rotation=45)
    plt.title("Open-Close")
    plt.subplot(1,2,2)
    sns.lineplot(x="date", y="high_low", data=df)
    plt.gca().xaxis.set_major_locator(plt.MaxNLocator(10))
    plt.xticks(rotation=45)
    plt.title("High-Low")

    plt.tight_layout()
    plt.savefig("plots/oc_hl_graphs.png")
    plt.close()
    return None

