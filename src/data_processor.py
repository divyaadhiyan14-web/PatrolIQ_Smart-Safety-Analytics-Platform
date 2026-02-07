"""
Data Preprocessing Module
Handles data loading, cleaning, and validation for Chicago crime dataset
"""

import pandas as pd
import numpy as np
from typing import Tuple, List, Dict
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataProcessor:
    """Process and clean Chicago crime dataset"""
    
    def __init__(self, sample_size: int = 500000):
        """
        Initialize DataProcessor
        
        Args:
            sample_size: Number of records to sample from dataset
        """
        self.sample_size = sample_size
        self.df = None
        self.original_shape = None
        
    def load_data(self, file_path: str) -> pd.DataFrame:
        """
        Load crime dataset from CSV file
        
        Args:
            file_path: Path to CSV file
            
        Returns:
            Loaded DataFrame
        """
        try:
            logger.info(f"Loading data from {file_path}")
            self.df = pd.read_csv(file_path, low_memory=False)
            self.original_shape = self.df.shape
            logger.info(f"Loaded {self.original_shape[0]} rows, {self.original_shape[1]} columns")
            return self.df
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise
    
    def sample_data(self, random_state: int = 42) -> pd.DataFrame:
        """
        Sample data to manageable size
        
        Args:
            random_state: Random seed for reproducibility
            
        Returns:
            Sampled DataFrame
        """
        if self.df is None:
            raise ValueError("Please load data first")
        
        logger.info(f"Sampling {self.sample_size} records from {len(self.df)} total records")
        self.df = self.df.sample(n=min(self.sample_size, len(self.df)), 
                                 random_state=random_state)
        logger.info(f"Sample shape: {self.df.shape}")
        return self.df
    
    def handle_missing_values(self, strategy: str = 'drop') -> pd.DataFrame:
        """
        Handle missing values in dataset
        
        Args:
            strategy: 'drop' or 'fill' method
            
        Returns:
            DataFrame with missing values handled
        """
        logger.info(f"Handling missing values using strategy: {strategy}")
        initial_missing = self.df.isnull().sum().sum()
        logger.info(f"Initial missing values: {initial_missing}")
        
        if strategy == 'drop':
            self.df = self.df.dropna()
        elif strategy == 'fill':
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns
            self.df[numeric_cols] = self.df[numeric_cols].fillna(self.df[numeric_cols].mean())
            
            categorical_cols = self.df.select_dtypes(include=['object']).columns
            self.df[categorical_cols] = self.df[categorical_cols].fillna('Unknown')
        
        final_missing = self.df.isnull().sum().sum()
        logger.info(f"Final missing values: {final_missing}")
        return self.df
    
    def remove_duplicates(self) -> pd.DataFrame:
        """
        Remove duplicate records
        
        Returns:
            DataFrame with duplicates removed
        """
        logger.info(f"Removing duplicates. Initial rows: {len(self.df)}")
        self.df = self.df.drop_duplicates()
        logger.info(f"After removing duplicates: {len(self.df)} rows")
        return self.df
    
    def validate_coordinates(self) -> pd.DataFrame:
        """
        Validate and clean geographic coordinates
        
        Returns:
            DataFrame with valid coordinates
        """
        logger.info("Validating geographic coordinates")
        
        # Chicago latitude range: ~41.6 to 42.0
        # Chicago longitude range: ~-87.9 to -87.5
        
        initial_len = len(self.df)
        
        if 'Latitude' in self.df.columns and 'Longitude' in self.df.columns:
            self.df = self.df[
                (self.df['Latitude'].between(41.6, 42.0)) &
                (self.df['Longitude'].between(-87.95, -87.5))
            ]
        
        logger.info(f"Removed {initial_len - len(self.df)} records with invalid coordinates")
        return self.df
    
    def get_data_quality_report(self) -> Dict:
        """
        Generate data quality report
        
        Returns:
            Dictionary with quality metrics
        """
        report = {
            'total_records': len(self.df),
            'total_columns': len(self.df.columns),
            'missing_values': self.df.isnull().sum().to_dict(),
            'duplicates': self.df.duplicated().sum(),
            'memory_usage_mb': self.df.memory_usage(deep=True).sum() / 1024**2,
            'dtypes': self.df.dtypes.to_dict()
        }
        return report
    
    def get_dataframe(self) -> pd.DataFrame:
        """Get processed dataframe"""
        return self.df.copy()
