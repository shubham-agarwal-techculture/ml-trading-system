from src.data.loader import load_ohlc
from src.data.cleaner import clean_data
from src.features.feature_pipeline import build_features
from src.utils.config_loader import load_config


def run_pipeline():
    config = load_config("config/config.yaml")

    df = load_ohlc("data/raw/NIFTY 50_minute.csv")
    df = clean_data(df)

    df = build_features(df, config)

    df.to_parquet("data/features/features.parquet")
    print("Feature pipeline completed.")
