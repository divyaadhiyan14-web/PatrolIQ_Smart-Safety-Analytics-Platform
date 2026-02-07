"""
Clustering Module
Implements geographic and temporal clustering algorithms
"""

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
import logging
from typing import Dict, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ClusteringAnalysis:
    """Perform clustering analysis on crime data"""
    
    def __init__(self):
        """Initialize clustering analysis"""
        self.models = {}
        self.scaler = StandardScaler()
        self.scaled_data = None
        self.labels = {}
        self.metrics = {}
    
    def prepare_data(self, df: pd.DataFrame, features: list) -> np.ndarray:
        """
        Prepare and scale data for clustering
        
        Args:
            df: Input DataFrame
            features: List of feature columns to use
            
        Returns:
            Scaled feature array
        """
        logger.info(f"Preparing data with {len(features)} features")
        
        X = df[features].values
        self.scaled_data = self.scaler.fit_transform(X)
        
        logger.info(f"Data shape: {self.scaled_data.shape}")
        return self.scaled_data
    
    def kmeans_clustering(self, n_clusters: int = 5, random_state: int = 42) -> np.ndarray:
        """
        K-Means clustering
        
        Args:
            n_clusters: Number of clusters
            random_state: Random seed
            
        Returns:
            Cluster labels
        """
        logger.info(f"Running K-Means clustering with {n_clusters} clusters")
        
        kmeans = KMeans(n_clusters=n_clusters, random_state=random_state, n_init=10)
        labels = kmeans.fit_predict(self.scaled_data)
        
        self.models['kmeans'] = kmeans
        self.labels['kmeans'] = labels
        
        # Calculate metrics
        silhouette = silhouette_score(self.scaled_data, labels)
        davies_bouldin = davies_bouldin_score(self.scaled_data, labels)
        calinski_harabasz = calinski_harabasz_score(self.scaled_data, labels)
        
        self.metrics['kmeans'] = {
            'silhouette_score': silhouette,
            'davies_bouldin_index': davies_bouldin,
            'calinski_harabasz_index': calinski_harabasz,
            'n_clusters': n_clusters
        }
        
        logger.info(f"K-Means - Silhouette: {silhouette:.4f}, Davies-Bouldin: {davies_bouldin:.4f}")
        
        return labels
    
    def dbscan_clustering(self, eps: float = 0.5, min_samples: int = 5) -> np.ndarray:
        """
        DBSCAN clustering
        
        Args:
            eps: Maximum distance between samples
            min_samples: Minimum samples in neighborhood
            
        Returns:
            Cluster labels
        """
        logger.info(f"Running DBSCAN clustering with eps={eps}, min_samples={min_samples}")
        
        dbscan = DBSCAN(eps=eps, min_samples=min_samples)
        labels = dbscan.fit_predict(self.scaled_data)
        
        self.models['dbscan'] = dbscan
        self.labels['dbscan'] = labels
        
        # Calculate metrics (filtering out noise label -1)
        mask = labels != -1
        if len(np.unique(labels[mask])) > 1:
            silhouette = silhouette_score(self.scaled_data[mask], labels[mask])
            davies_bouldin = davies_bouldin_score(self.scaled_data[mask], labels[mask])
            calinski_harabasz = calinski_harabasz_score(self.scaled_data[mask], labels[mask])
        else:
            silhouette = davies_bouldin = calinski_harabasz = 0
        
        n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
        n_noise = list(labels).count(-1)
        
        self.metrics['dbscan'] = {
            'silhouette_score': silhouette,
            'davies_bouldin_index': davies_bouldin,
            'calinski_harabasz_index': calinski_harabasz,
            'n_clusters': n_clusters,
            'n_noise_points': n_noise
        }
        
        logger.info(f"DBSCAN - Clusters: {n_clusters}, Noise points: {n_noise}")
        logger.info(f"Silhouette: {silhouette:.4f}, Davies-Bouldin: {davies_bouldin:.4f}")
        
        return labels
    
    def hierarchical_clustering(self, n_clusters: int = 5, linkage: str = 'ward') -> np.ndarray:
        """
        Hierarchical clustering
        
        Args:
            n_clusters: Number of clusters
            linkage: Linkage criterion
            
        Returns:
            Cluster labels
        """
        logger.info(f"Running Hierarchical clustering with {n_clusters} clusters, linkage={linkage}")
        
        hierarchical = AgglomerativeClustering(n_clusters=n_clusters, linkage=linkage)
        labels = hierarchical.fit_predict(self.scaled_data)
        
        self.models['hierarchical'] = hierarchical
        self.labels['hierarchical'] = labels
        
        # Calculate metrics
        silhouette = silhouette_score(self.scaled_data, labels)
        davies_bouldin = davies_bouldin_score(self.scaled_data, labels)
        calinski_harabasz = calinski_harabasz_score(self.scaled_data, labels)
        
        self.metrics['hierarchical'] = {
            'silhouette_score': silhouette,
            'davies_bouldin_index': davies_bouldin,
            'calinski_harabasz_index': calinski_harabasz,
            'n_clusters': n_clusters
        }
        
        logger.info(f"Hierarchical - Silhouette: {silhouette:.4f}, Davies-Bouldin: {davies_bouldin:.4f}")
        
        return labels
    
    def find_optimal_k(self, k_range: list = None, method: str = 'silhouette') -> Dict:
        """
        Find optimal number of clusters using elbow/silhouette method
        
        Args:
            k_range: Range of k values to test
            method: 'silhouette' or 'inertia'
            
        Returns:
            Dictionary with results for each k
        """
        if k_range is None:
            k_range = range(2, 11)
        
        logger.info(f"Finding optimal k using {method} method for k_range={list(k_range)}")
        
        results = {}
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            labels = kmeans.fit_predict(self.scaled_data)
            
            if method == 'silhouette':
                score = silhouette_score(self.scaled_data, labels)
                results[k] = {
                    'score': score,
                    'model': kmeans,
                    'labels': labels
                }
                logger.info(f"k={k}: Silhouette Score={score:.4f}")
            else:
                results[k] = {
                    'inertia': kmeans.inertia_,
                    'model': kmeans,
                    'labels': labels
                }
                logger.info(f"k={k}: Inertia={kmeans.inertia_:.4f}")
        
        return results
    
    def get_metrics_summary(self) -> pd.DataFrame:
        """
        Get summary of all clustering metrics
        
        Returns:
            DataFrame with metrics
        """
        metrics_list = []
        for algorithm, metrics in self.metrics.items():
            row = {'Algorithm': algorithm}
            row.update(metrics)
            metrics_list.append(row)
        
        return pd.DataFrame(metrics_list)
    
    def get_labels(self, algorithm: str) -> np.ndarray:
        """Get cluster labels for specific algorithm"""
        return self.labels.get(algorithm, None)
    
    def get_model(self, algorithm: str):
        """Get fitted model for specific algorithm"""
        return self.models.get(algorithm, None)
