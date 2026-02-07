"""
Feature Engineering Module
Creates new features from raw crime dataset for analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FeatureEngineer:
    """Engineer features for crime analysis"""
    
    def __init__(self, df: pd.DataFrame):
        """
        Initialize FeatureEngineer
        
        Args:
            df: Input DataFrame
        """
        self.df = df.copy()
        self.engineered_features = []
    
    def create_temporal_features(self, date_column: str = 'Date') -> pd.DataFrame:
        """
        Extract temporal features from date column
        
        Args:
            date_column: Name of datetime column
            
        Returns:
            DataFrame with new temporal features
        """
        logger.info("Creating temporal features")
        
        try:
            self.df[date_column] = pd.to_datetime(self.df[date_column])
            
            # Extract temporal components
            self.df['Hour'] = self.df[date_column].dt.hour
            self.df['Day_of_Week'] = self.df[date_column].dt.day_name()
            self.df['Month'] = self.df[date_column].dt.month
            self.df['Year'] = self.df[date_column].dt.year
            self.df['Day_of_Month'] = self.df[date_column].dt.day
            self.df['Week_of_Year'] = self.df[date_column].dt.isocalendar().week
            
            # Season mapping
            season_map = {12: 'Winter', 1: 'Winter', 2: 'Winter',
                         3: 'Spring', 4: 'Spring', 5: 'Spring',
                         6: 'Summer', 7: 'Summer', 8: 'Summer',
                         9: 'Fall', 10: 'Fall', 11: 'Fall'}
            self.df['Season'] = self.df['Month'].map(season_map)
            
            # Boolean flags
            self.df['Is_Weekend'] = self.df['Day_of_Week'].isin(['Saturday', 'Sunday']).astype(int)
            self.df['Is_Weekday'] = ~self.df['Is_Weekend'].astype(bool).astype(int)
            
            # Time of day categorization
            def categorize_time(hour):
                if 0 <= hour < 6:
                    return 'Late_Night'
                elif 6 <= hour < 12:
                    return 'Morning'
                elif 12 <= hour < 18:
                    return 'Afternoon'
                else:
                    return 'Evening'
            
            self.df['Time_of_Day'] = self.df['Hour'].apply(categorize_time)
            
            self.engineered_features.extend(['Hour', 'Day_of_Week', 'Month', 'Year',
                                            'Season', 'Is_Weekend', 'Is_Weekday',
                                            'Time_of_Day', 'Week_of_Year', 'Day_of_Month'])
            
            logger.info(f"Created {len(self.engineered_features)} temporal features")
            
        except Exception as e:
            logger.error(f"Error creating temporal features: {str(e)}")
            raise
        
        return self.df
    
    def create_crime_severity_score(self, crime_type_column: str = 'Primary Type') -> pd.DataFrame:
        """
        Create crime severity score based on crime type
        
        Args:
            crime_type_column: Name of crime type column
            
        Returns:
            DataFrame with crime severity score
        """
        logger.info("Creating crime severity score")
        
        # Define severity levels for different crime types
        severity_map = {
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
            'PROSTITUTION': 3,
            'LIQUOR LAW VIOLATION': 2,
            'STALKING': 6,
            'INTIMIDATION': 6,
        }
        
        self.df['Crime_Severity_Score'] = self.df[crime_type_column].map(severity_map).fillna(3)
        self.engineered_features.append('Crime_Severity_Score')
        
        logger.info("Crime severity score created")
        return self.df
    
    def create_geographic_features(self, lat_col: str = 'Latitude', 
                                   lon_col: str = 'Longitude') -> pd.DataFrame:
        """
        Create geographic-based features
        
        Args:
            lat_col: Latitude column name
            lon_col: Longitude column name
            
        Returns:
            DataFrame with geographic features
        """
        logger.info("Creating geographic features")
        
        # Distance from city center (Millennium Park coordinates)
        chicago_center_lat, chicago_center_lon = 41.8825, -87.6233
        
        self.df['Distance_from_Center'] = np.sqrt(
            (self.df[lat_col] - chicago_center_lat)**2 + 
            (self.df[lon_col] - chicago_center_lon)**2
        ) * 69  # Convert degrees to miles
        
        # Geographic bins (grid-based clustering)
        self.df['Lat_Bin'] = pd.cut(self.df[lat_col], bins=10)
        self.df['Lon_Bin'] = pd.cut(self.df[lon_col], bins=10)
        
        self.engineered_features.extend(['Distance_from_Center', 'Lat_Bin', 'Lon_Bin'])
        
        logger.info("Geographic features created")
        return self.df
    
    def encode_categorical_features(self, columns: list = None) -> pd.DataFrame:
        """
        Encode categorical features
        
        Args:
            columns: List of columns to encode
            
        Returns:
            DataFrame with encoded features
        """
        logger.info("Encoding categorical features")
        
        if columns is None:
            columns = ['Day_of_Week', 'Season', 'Time_of_Day']
        
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        season_order = ['Winter', 'Spring', 'Summer', 'Fall']
        time_order = ['Late_Night', 'Morning', 'Afternoon', 'Evening']
        
        if 'Day_of_Week' in columns and 'Day_of_Week' in self.df.columns:
            self.df['Day_of_Week_Numeric'] = pd.Categorical(
                self.df['Day_of_Week'], 
                categories=day_order, 
                ordered=True
            ).codes
        
        if 'Season' in columns and 'Season' in self.df.columns:
            self.df['Season_Numeric'] = pd.Categorical(
                self.df['Season'],
                categories=season_order,
                ordered=True
            ).codes
        
        if 'Time_of_Day' in columns and 'Time_of_Day' in self.df.columns:
            self.df['Time_of_Day_Numeric'] = pd.Categorical(
                self.df['Time_of_Day'],
                categories=time_order,
                ordered=True
            ).codes
        
        logger.info("Categorical encoding completed")
        return self.df
    
    def get_engineered_dataframe(self) -> pd.DataFrame:
        """Get dataframe with engineered features"""
        return self.df.copy()
    
    def get_engineered_features_list(self) -> list:
        """Get list of engineered feature names"""
        return self.engineered_features.copy()
