import numpy as np


def create_windows(df, window_size=20):
    data = df["close"].values
    windows = []

    for i in range(len(data) - window_size):
        windows.append(data[i : i + window_size])

    return np.array(windows)
