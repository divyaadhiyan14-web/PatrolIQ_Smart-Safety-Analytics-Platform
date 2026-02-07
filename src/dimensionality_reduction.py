"""
Dimensionality Reduction Module
Implements PCA, t-SNE, and UMAP for feature reduction and visualization
"""

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.manifold import TSNE
import logging
from typing import Tuple, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to import UMAP, but continue if not available
try:
    import umap
    UMAP_AVAILABLE = True
except ImportError:
    UMAP_AVAILABLE = False
    logger.warning("UMAP not available. Install with: pip install umap-learn")


class DimensionalityReduction:
    """Perform dimensionality reduction on crime data"""
    
    def __init__(self):
        """Initialize dimensionality reduction"""
        self.scaler = StandardScaler()
        self.pca_model = None
        self.tsne_model = None
        self.umap_model = None
        self.scaled_data = None
        self.pca_data = None
        self.tsne_data = None
        self.umap_data = None
        self.variance_explained = None
    
    def prepare_data(self, df: pd.DataFrame, features: list) -> np.ndarray:
        """
        Prepare and scale data for dimensionality reduction
        
        Args:
            df: Input DataFrame
            features: List of feature columns
            
        Returns:
            Scaled feature array
        """
        logger.info(f"Preparing data with {len(features)} features")
        
        X = df[features].values
        self.scaled_data = self.scaler.fit_transform(X)
        
        logger.info(f"Data shape: {self.scaled_data.shape}")
        return self.scaled_data
    
    def apply_pca(self, n_components: int = 2, variance_threshold: float = 0.7) -> np.ndarray:
        """
        Apply PCA for dimensionality reduction
        
        Args:
            n_components: Number of principal components (or variance threshold)
            variance_threshold: If float < 1, select n_components to explain variance
            
        Returns:
            Transformed data
        """
        logger.info(f"Applying PCA with n_components={n_components}")
        
        if variance_threshold < 1:
            self.pca_model = PCA(n_components=variance_threshold)
        else:
            self.pca_model = PCA(n_components=n_components)
        
        self.pca_data = self.pca_model.fit_transform(self.scaled_data)
        self.variance_explained = self.pca_model.explained_variance_ratio_
        
        cumulative_variance = np.cumsum(self.variance_explained)
        n_components_used = len(self.variance_explained)
        
        logger.info(f"PCA - Components: {n_components_used}")
        logger.info(f"Total Variance Explained: {cumulative_variance[-1]:.4f}")
        for i, var in enumerate(self.variance_explained):
            logger.info(f"  PC{i+1}: {var:.4f} (Cumulative: {cumulative_variance[i]:.4f})")
        
        return self.pca_data
    
    def get_pca_transformed_data(self) -> np.ndarray:
        """Get PCA transformed data"""
        return self.pca_data
    
    def get_variance_explained(self) -> np.ndarray:
        """Get explained variance ratio for each component"""
        return self.variance_explained
    
    def get_feature_importance(self, n_features: int = 10) -> pd.DataFrame:
        """
        Get feature importance from PCA loadings
        
        Args:
            n_features: Number of top features to return
            
        Returns:
            DataFrame with feature importance
        """
        if self.pca_model is None:
            raise ValueError("PCA must be applied first")
        
        loadings = self.pca_model.components_
        abs_loadings = np.abs(loadings)
        
        feature_importance = []
        for i, loading in enumerate(abs_loadings):
            top_indices = np.argsort(loading)[-n_features:][::-1]
            for idx in top_indices:
                feature_importance.append({
                    'Component': f'PC{i+1}',
                    'Feature_Index': idx,
                    'Loading': loading[idx]
                })
        
        importance_df = pd.DataFrame(feature_importance)
        return importance_df.sort_values('Loading', ascending=False)
    
    def apply_tsne(self, n_components: int = 2, perplexity: int = 30, 
                   n_iter: int = 1000, random_state: int = 42) -> np.ndarray:
        """
        Apply t-SNE for 2D/3D visualization
        
        Args:
            n_components: Number of dimensions for output (2 or 3)
            perplexity: Perplexity parameter
            n_iter: Number of iterations
            random_state: Random seed
            
        Returns:
            Transformed data
        """
        logger.info(f"Applying t-SNE with n_components={n_components}, perplexity={perplexity}")
        
        self.tsne_model = TSNE(
            n_components=n_components,
            perplexity=perplexity,
            max_iter=n_iter,
            random_state=random_state,
            verbose=1
        )
        
        self.tsne_data = self.tsne_model.fit_transform(self.scaled_data)
        
        logger.info(f"t-SNE - Output shape: {self.tsne_data.shape}")
        logger.info(f"t-SNE - KL divergence: {self.tsne_model.kl_divergence_:.4f}")
        
        return self.tsne_data
    
    def get_tsne_transformed_data(self) -> np.ndarray:
        """Get t-SNE transformed data"""
        return self.tsne_data
    
    def apply_umap(self, n_components: int = 2, n_neighbors: int = 15, 
                   min_dist: float = 0.1, metric: str = 'euclidean') -> np.ndarray:
        """
        Apply UMAP for dimensionality reduction
        
        Args:
            n_components: Number of dimensions
            n_neighbors: Number of neighbors
            min_dist: Minimum distance between points
            metric: Distance metric
            
        Returns:
            Transformed data
        """
        if not UMAP_AVAILABLE:
            logger.warning("UMAP not available. Install with: pip install umap-learn")
            return None
        
        logger.info(f"Applying UMAP with n_components={n_components}, n_neighbors={n_neighbors}")
        
        self.umap_model = umap.UMAP(
            n_components=n_components,
            n_neighbors=n_neighbors,
            min_dist=min_dist,
            metric=metric,
            random_state=42
        )
        
        self.umap_data = self.umap_model.fit_transform(self.scaled_data)
        
        logger.info(f"UMAP - Output shape: {self.umap_data.shape}")
        
        return self.umap_data
    
    def get_umap_transformed_data(self) -> np.ndarray:
        """Get UMAP transformed data"""
        return self.umap_data
    
    def get_summary(self) -> Dict:
        """Get summary of dimensionality reduction results"""
        summary = {
            'original_dimensions': self.scaled_data.shape[1] if self.scaled_data is not None else None,
            'methods_applied': []
        }
        
        if self.pca_data is not None:
            summary['methods_applied'].append({
                'method': 'PCA',
                'output_dimensions': self.pca_data.shape[1],
                'cumulative_variance': np.sum(self.variance_explained)
            })
        
        if self.tsne_data is not None:
            summary['methods_applied'].append({
                'method': 't-SNE',
                'output_dimensions': self.tsne_data.shape[1]
            })
        
        if self.umap_data is not None:
            summary['methods_applied'].append({
                'method': 'UMAP',
                'output_dimensions': self.umap_data.shape[1]
            })
        
        return summary
