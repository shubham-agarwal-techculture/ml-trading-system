from sklearn.cluster import KMeans


class ClusterModel:
    def __init__(self, n_clusters=4):
        self.model = KMeans(n_clusters=n_clusters)

    def fit_predict(self, X):
        return self.model.fit_predict(X)
