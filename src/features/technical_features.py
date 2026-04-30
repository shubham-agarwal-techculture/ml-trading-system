def add_technical_features(df):
    df["sma_10"] = df["close"].rolling(10).mean()
    df["sma_20"] = df["close"].rolling(20).mean()
    df["momentum"] = df["close"] - df["close"].shift(10)
    return df
