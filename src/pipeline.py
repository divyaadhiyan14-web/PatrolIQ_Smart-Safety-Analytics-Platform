"""
Main Analysis Pipeline
Complete workflow for crime data analysis
"""

import pandas as pd
import numpy as np
import logging
import os
from typing import Dict, Tuple
import joblib

from src.data_processor import DataProcessor
from src.feature_engineer import FeatureEngineer
from src.clustering import ClusteringAnalysis
from src.dimensionality_reduction import DimensionalityReduction
from src.mlflow_tracker import MLflowTracker

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CrimeAnalysisPipeline:
    """Complete crime analysis pipeline"""
    
    def __init__(self, config_dict: Dict = None):
        """
        Initialize pipeline
        
        Args:
            config_dict: Configuration dictionary
        """
        self.config = config_dict or {}
        self.data_processor = None
        self.feature_engineer = None
        self.clustering = None
        self.dim_reduction = None
        self.mlflow_tracker = None
        self.df = None
        self.results = {}
    
    def run_full_pipeline(self, file_path: str):
        """
        Run complete analysis pipeline
        
        Args:
            file_path: Path to crime dataset CSV
        """
        logger.info("="*80)
        logger.info("Starting Complete Crime Analysis Pipeline")
        logger.info("="*80)
        
        try:
            # Step 1: Data Loading and Preprocessing
            logger.info("\n[STEP 1] Data Loading and Preprocessing")
            self.df = self._load_and_preprocess_data(file_path)
            
            # Step 2: Feature Engineering
            logger.info("\n[STEP 2] Feature Engineering")
            self.df = self._engineer_features()
            
            # Step 3: Clustering Analysis
            logger.info("\n[STEP 3] Clustering Analysis")
            self._run_clustering_analysis()
            
            # Step 4: Dimensionality Reduction
            logger.info("\n[STEP 4] Dimensionality Reduction")
            self._run_dimensionality_reduction()
            
            logger.info("\n" + "="*80)
            logger.info("Pipeline Completed Successfully!")
            logger.info("="*80)
            
        except Exception as e:
            logger.error(f"Pipeline failed: {str(e)}")
            raise
    
    def _load_and_preprocess_data(self, file_path: str) -> pd.DataFrame:
        """Load and preprocess data"""
        self.data_processor = DataProcessor()
        
        # Load data
        self.data_processor.load_data(file_path)
        
        # Sample data
        self.data_processor.sample_data(random_state=42)
        
        # Remove duplicates
        self.data_processor.remove_duplicates()
        
        # Handle missing values
        self.data_processor.handle_missing_values(strategy='drop')
        
        # Validate coordinates
        self.data_processor.validate_coordinates()
        
        # Get quality report
        quality_report = self.data_processor.get_data_quality_report()
        self.results['data_quality'] = quality_report
        
        logger.info("\nData Quality Report:")
        logger.info(f"  Total Records: {quality_report['total_records']}")
        logger.info(f"  Total Features: {quality_report['total_columns']}")
        logger.info(f"  Duplicates Remaining: {quality_report['duplicates']}")
        logger.info(f"  Memory Usage: {quality_report['memory_usage_mb']:.2f} MB")
        
        return self.data_processor.get_dataframe()
    
    def _engineer_features(self) -> pd.DataFrame:
        """Engineer features"""
        self.feature_engineer = FeatureEngineer(self.df)
        
        # Create temporal features
        self.feature_engineer.create_temporal_features(date_column='Date')
        
        # Create crime severity scores
        self.feature_engineer.create_crime_severity_score()
        
        # Create geographic features
        self.feature_engineer.create_geographic_features()
        
        # Encode categorical features
        self.feature_engineer.encode_categorical_features()
        
        engineered_df = self.feature_engineer.get_engineered_dataframe()
        self.results['engineered_features'] = self.feature_engineer.get_engineered_features_list()
        
        logger.info(f"\nEngineered {len(self.results['engineered_features'])} new features")
        logger.info(f"Total features in dataset: {len(engineered_df.columns)}")
        
        return engineered_df
    
    def _run_clustering_analysis(self):
        """Run clustering analysis"""
        self.clustering = ClusteringAnalysis()
        
        # Prepare geographic features for clustering
        geographic_features = ['Latitude', 'Longitude']
        self.clustering.prepare_data(self.df, geographic_features)
        
        # Find optimal K
        logger.info("\nFinding optimal number of clusters...")
        k_results = self.clustering.find_optimal_k(k_range=range(3, 11), method='silhouette')
        self.results['optimal_k_analysis'] = {k: v for k, v in k_results.items() if 'score' in v}
        
        best_k = max(self.results['optimal_k_analysis'].items(), 
                    key=lambda x: x[1]['score'])[0]
        logger.info(f"Optimal k: {best_k}")
        
        # Run clustering algorithms
        logger.info("\nRunning clustering algorithms...")
        
        # K-Means
        self.clustering.kmeans_clustering(n_clusters=best_k)
        
        # DBSCAN
        self.clustering.dbscan_clustering(eps=0.03, min_samples=5)
        
        # Hierarchical
        self.clustering.hierarchical_clustering(n_clusters=best_k)
        
        # Get metrics summary
        metrics_df = self.clustering.get_metrics_summary()
        self.results['clustering_metrics'] = metrics_df.to_dict()
        
        logger.info("\nClustering Metrics Summary:")
        logger.info(metrics_df.to_string())
    
    def _run_dimensionality_reduction(self):
        """Run dimensionality reduction"""
        self.dim_reduction = DimensionalityReduction()
        
        # Select numeric features for dimensionality reduction
        numeric_features = self.df.select_dtypes(include=[np.number]).columns.tolist()
        
        # Remove cluster labels if they exist
        numeric_features = [f for f in numeric_features if f not in ['Cluster_KMeans', 'Cluster_DBSCAN']]
        
        logger.info(f"\nPreparing {len(numeric_features)} numeric features")
        self.dim_reduction.prepare_data(self.df, numeric_features)
        
        # PCA
        logger.info("\nApplying PCA...")
        pca_data = self.dim_reduction.apply_pca(variance_threshold=0.7)
        self.results['pca_variance_explained'] = self.dim_reduction.get_variance_explained().tolist()
        
        # t-SNE
        logger.info("\nApplying t-SNE...")
        try:
            tsne_data = self.dim_reduction.apply_tsne(n_components=2, perplexity=30)
            self.results['tsne_applied'] = True
        except Exception as e:
            logger.warning(f"t-SNE failed: {str(e)}")
            self.results['tsne_applied'] = False
        
        # Print summary
        logger.info("\nDimensionality Reduction Summary:")
        summary = self.dim_reduction.get_summary()
        for key, value in summary.items():
            logger.info(f"  {key}: {value}")
    
    def save_results(self, output_dir: str = "results"):
        """Save analysis results"""
        os.makedirs(output_dir, exist_ok=True)
        
        # Save processed dataframe
        self.df.to_csv(f"{output_dir}/processed_data.csv", index=False)
        logger.info(f"Saved processed data to {output_dir}/processed_data.csv")
        
        # Save models
        if self.clustering:
            joblib.dump(self.clustering.models, f"{output_dir}/clustering_models.pkl")
            logger.info(f"Saved clustering models")
        
        if self.dim_reduction:
            joblib.dump(self.dim_reduction, f"{output_dir}/dimensionality_reduction.pkl")
            logger.info(f"Saved dimensionality reduction models")
        
        logger.info(f"Results saved to {output_dir}")
    
    def get_results(self) -> Dict:
        """Get analysis results"""
        return self.results
