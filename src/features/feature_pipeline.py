from .statistical_features import add_stat_features
from .technical_features import add_technical_features
from .ml_features import create_windows
from src.models.pca_model import PCAModel
from src.models.clustering import ClusterModel


def build_features(df, config):
    if config["features"]["use_statistical"]:
        df = add_stat_features(df)

    if config["features"]["use_technical"]:
        df = add_technical_features(df)

    if config["features"]["use_ml"]:
        windows = create_windows(df, config["data"]["window_size"])

        pca = PCAModel(config["ml"]["pca_components"])
        latent = pca.fit_transform(windows)

        cluster = ClusterModel(config["ml"]["n_clusters"])
        regimes = cluster.fit_predict(latent)

        df = df.iloc[-len(latent) :]
        df[[f"pca_{i}" for i in range(latent.shape[1])]] = latent
        df["regime"] = regimes

    return df
