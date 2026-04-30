import pandas as pd
import numpy as np


def add_stat_features(df: pd.DataFrame) -> pd.DataFrame:
    df["returns"] = np.log(df["close"]).diff()
    df["rolling_mean"] = df["close"].rolling(20).mean()
    df["rolling_std"] = df["close"].rolling(20).std()
    df["zscore"] = (df["close"] - df["rolling_mean"]) / df["rolling_std"]
    return df
