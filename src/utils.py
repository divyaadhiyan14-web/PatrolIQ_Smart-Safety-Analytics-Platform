"""
Utility functions for PatrolIQ analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import List, Dict, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_config(config_path: str = "config/config.yaml") -> Dict:
    """
    Load configuration from YAML file
    
    Args:
        config_path: Path to config file
        
    Returns:
        Configuration dictionary
    """
    import yaml
    
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    
    logger.info(f"Loaded configuration from {config_path}")
    return config


def get_crime_severity_levels() -> Dict:
    """
    Get predefined crime severity levels
    
    Returns:
        Dictionary mapping crime types to severity scores
    """
    return {
        'HOMICIDE': 10,
        'CRIM SEXUAL ASSAULT': 9,
        'ROBBERY': 9,
        'AGGRAVATED ASSAULT': 8,
        'AGGRAVATED BATTERY': 8,
        'BURGLARY': 7,
        'MOTOR VEHICLE THEFT': 7,
        'KIDNAPPING': 9,
        'ARSON': 8,
        'ASSAULT': 6,
        'BATTERY': 6,
        'THEFT': 5,
        'DECEPTIVE PRACTICE': 4,
        'CRIMINAL DAMAGE': 5,
        'NARCOTICS': 6,
        'WEAPONS VIOLATION': 7,
        'PUBLIC PEACE VIOLATION': 4,
        'CRIMINAL TRESPASS': 3,
        'STALKING': 6,
        'INTIMIDATION': 6,
    }


def print_dataframe_info(df: pd.DataFrame, name: str = "DataFrame") -> None:
    """
    Print comprehensive dataframe information
    
    Args:
        df: Input DataFrame
        name: DataFrame name for printing
    """
    logger.info(f"\n{'='*60}")
    logger.info(f"{name} Information")
    logger.info(f"{'='*60}")
    logger.info(f"Shape: {df.shape}")
    logger.info(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    logger.info(f"\nData Types:\n{df.dtypes}")
    logger.info(f"\nMissing Values:\n{df.isnull().sum()}")
    logger.info(f"\nNumerical Summary:\n{df.describe()}")
    logger.info(f"{'='*60}\n")


def get_top_values(df: pd.DataFrame, column: str, n: int = 10) -> pd.DataFrame:
    """
    Get top N values for a column
    
    Args:
        df: Input DataFrame
        column: Column name
        n: Number of top values
        
    Returns:
        DataFrame with top values and counts
    """
    return df[column].value_counts().head(n).reset_index()


def normalize_coordinates(lat: np.ndarray, lon: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """
    Normalize geographic coordinates to 0-1 range
    
    Args:
        lat: Latitude array
        lon: Longitude array
        
    Returns:
        Normalized latitude and longitude arrays
    """
    lat_norm = (lat - lat.min()) / (lat.max() - lat.min())
    lon_norm = (lon - lon.min()) / (lon.max() - lon.min())
    
    return lat_norm, lon_norm


def calculate_crime_density(df: pd.DataFrame, lat_col: str = 'Latitude', 
                           lon_col: str = 'Longitude', grid_size: int = 10) -> np.ndarray:
    """
    Calculate crime density on a grid
    
    Args:
        df: Input DataFrame
        lat_col: Latitude column
        lon_col: Longitude column
        grid_size: Number of grid cells
        
    Returns:
        2D array with crime density
    """
    lat_bins = np.linspace(df[lat_col].min(), df[lat_col].max(), grid_size)
    lon_bins = np.linspace(df[lon_col].min(), df[lon_col].max(), grid_size)
    
    density, _, _ = np.histogram2d(df[lat_col], df[lon_col], 
                                  bins=[lat_bins, lon_bins])
    
    return density


def get_temporal_statistics(df: pd.DataFrame) -> Dict:
    """
    Get temporal statistics from crime data
    
    Args:
        df: Input DataFrame with temporal features
        
    Returns:
        Dictionary with temporal statistics
    """
    stats = {}
    
    if 'Hour' in df.columns:
        stats['peak_hour'] = df['Hour'].value_counts().idxmax()
        stats['crimes_per_hour'] = df['Hour'].value_counts().to_dict()
    
    if 'Day_of_Week' in df.columns:
        stats['peak_day'] = df['Day_of_Week'].value_counts().idxmax()
        stats['weekend_crimes'] = len(df[df['Is_Weekend'] == 1])
        stats['weekday_crimes'] = len(df[df['Is_Weekend'] == 0])
    
    if 'Month' in df.columns:
        stats['peak_month'] = df['Month'].value_counts().idxmax()
        stats['crimes_per_month'] = df['Month'].value_counts().to_dict()
    
    return stats


def evaluate_clustering(labels: np.ndarray, X: np.ndarray, 
                       metrics: List[str] = None) -> Dict:
    """
    Evaluate clustering with multiple metrics
    
    Args:
        labels: Cluster labels
        X: Feature data
        metrics: List of metrics to calculate
        
    Returns:
        Dictionary with evaluation metrics
    """
    from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
    
    results = {}
    
    if metrics is None or 'silhouette' in metrics:
        results['silhouette_score'] = silhouette_score(X, labels)
    
    if metrics is None or 'davies_bouldin' in metrics:
        results['davies_bouldin_index'] = davies_bouldin_score(X, labels)
    
    if metrics is None or 'calinski_harabasz' in metrics:
        results['calinski_harabasz_index'] = calinski_harabasz_score(X, labels)
    
    return results


def format_results_table(results_dict: Dict) -> pd.DataFrame:
    """
    Format results dictionary as DataFrame
    
    Args:
        results_dict: Results dictionary
        
    Returns:
        Formatted DataFrame
    """
    df = pd.DataFrame([results_dict])
    return df.T.reset_index().rename(columns={'index': 'Metric', 0: 'Value'})


def save_model(model, filepath: str) -> None:
    """
    Save model using joblib
    
    Args:
        model: Model to save
        filepath: Path to save
    """
    import joblib
    joblib.dump(model, filepath)
    logger.info(f"Model saved to {filepath}")


def load_model(filepath: str):
    """
    Load model using joblib
    
    Args:
        filepath: Path to model file
        
    Returns:
        Loaded model
    """
    import joblib
    model = joblib.load(filepath)
    logger.info(f"Model loaded from {filepath}")
    return model


def create_summary_report(results: Dict, output_file: str = "results/analysis_report.txt") -> None:
    """
    Create text summary report
    
    Args:
        results: Analysis results dictionary
        output_file: Output file path
    """
    with open(output_file, 'w') as f:
        f.write("="*80 + "\n")
        f.write("PATROLIQ - CRIME ANALYSIS REPORT\n")
        f.write("="*80 + "\n\n")
        
        for section, content in results.items():
            f.write(f"\n{section.upper()}\n")
            f.write("-"*40 + "\n")
            if isinstance(content, dict):
                for key, value in content.items():
                    f.write(f"  {key}: {value}\n")
            elif isinstance(content, list):
                for item in content:
                    f.write(f"  - {item}\n")
            else:
                f.write(f"  {content}\n")
    
    logger.info(f"Report saved to {output_file}")
